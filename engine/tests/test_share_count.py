"""The share count must match today's price, whatever unit or date the 10-K used."""

import tempfile
from unittest.mock import patch

import pytest

from openquant.data import DataFetcher, InsufficientDataError


def annual(values, unit="USD"):
    return {"units": {unit: [
        {"end": f"{2018 + i}-12-31", "val": v, "form": "10-K", "fp": "FY",
         "filed": f"{2019 + i}-02-20"} for i, v in enumerate(values)
    ]}}


def facts(shares, cover=None):
    gaap = {
        "Revenues": annual([20e9] * 6),
        "NetCashProvidedByUsedInOperatingActivities": annual([9e9] * 6),
        "PaymentsToAcquirePropertyPlantAndEquipment": annual([2e9] * 6),
        "LongTermDebt": annual([40e9] * 6),
        "CommonStockSharesOutstanding": annual(shares, "shares"),
    }
    found = {"us-gaap": gaap}
    if cover:
        found["dei"] = {"EntityCommonStockSharesOutstanding": {"units": {"shares": [
            {"end": end, "val": val, "form": "10-Q", "filed": end} for end, val in cover
        ]}}}
    return {"facts": found}


def latest_shares(data):
    fetcher = DataFetcher(cache_dir=tempfile.mkdtemp())
    with patch.object(fetcher.edgar, "get_cik", return_value="1"), \
         patch.object(fetcher.edgar, "get_company_info", return_value={"name": "T"}), \
         patch.object(fetcher.edgar, "get_facts", return_value=data):
        statements = fetcher.get_financial_statements("TEST")
    return statements.shares_outstanding.dropna().iloc[-1]


def test_a_count_filed_in_millions_is_replaced_by_the_cover_page():
    """McDonald's files 716.4 in its accounts and 705,784,744 on the cover."""
    data = facts([750.1, 745.0, 741.3, 732.3, 721.9, 716.4], [("2024-09-30", 705_784_744)])
    assert latest_shares(data) == 705_784_744


def test_a_split_since_the_last_annual_report_is_picked_up():
    data = facts([430e6] * 6, [("2023-12-31", 430e6), ("2024-09-30", 4.3e9)])
    assert latest_shares(data) == 4.3e9


def test_an_older_cover_page_is_ignored():
    data = facts([430e6] * 5 + [420e6], [("2022-09-30", 450e6)])
    assert latest_shares(data) == 420e6


def test_an_impossible_count_is_refused():
    with pytest.raises(InsufficientDataError, match="share count"):
        latest_shares(facts([716.4] * 6))
