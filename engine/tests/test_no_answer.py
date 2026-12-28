"""A valuation question without an answer gives None, never a number that looks right."""
from types import SimpleNamespace

import pytest

from openquant.valuation.assumption_diagnostic import DiagnosticBuilder, DiagnosticRating
from openquant.valuation.dcf import DCFScenario
from openquant.valuation.reverse_dcf import ReverseDCFResult


def _scenario(price):
    numbers = dict.fromkeys(DCFScenario.__dataclass_fields__, 1.0)
    return DCFScenario(**{**numbers, "intrinsic_value_per_share": 120.0, "current_price": price})


def _reverse(implied, median):
    numbers = dict.fromkeys(ReverseDCFResult.__dataclass_fields__, 1.0)
    return ReverseDCFResult(
        **{**numbers, "implied_growth_rate": implied, "historical_median_growth": median}
    )


def _growth_score(implied, median):
    dcf = SimpleNamespace(base=SimpleNamespace(growth_rate=implied))
    return DiagnosticBuilder()._score_growth_reasonableness(dcf, _reverse(implied, median))


def test_upside_needs_a_positive_price():
    assert _scenario(100.0).upside_downside == pytest.approx(0.20)
    assert _scenario(0.0).upside_downside is None
    assert _scenario(-5.0).upside_downside is None


def test_growth_ratio_needs_a_positive_history():
    assert _reverse(0.10, 0.05).implied_vs_historical_ratio == pytest.approx(2.0)
    assert _reverse(0.10, 0.0).implied_vs_historical_ratio is None
    # -2% / -1% = 2 would read as "above average", although growth is lower.
    assert _reverse(-0.02, -0.01).implied_vs_historical_ratio is None


@pytest.mark.parametrize("median", [0.0, -0.05])
@pytest.mark.parametrize(
    "implied, rating",
    [(0.15, DiagnosticRating.RED), (0.08, DiagnosticRating.AMBER), (0.02, DiagnosticRating.GREEN)],
)
def test_diagnostic_without_a_ratio_uses_gdp_only(median, implied, rating):
    score = _growth_score(implied, median)
    text = f"{score.message} {score.detail or ''}"
    assert score.rating == rating
    assert "×" not in text
    assert "consistent with history" not in text


def test_diagnostic_still_compares_with_a_positive_history():
    assert _growth_score(0.05, 0.02).rating == DiagnosticRating.RED
    assert "2.5×" in _growth_score(0.05, 0.02).detail
    assert "consistent with history" in _growth_score(0.05, 0.05).message
