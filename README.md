# OpenQuant

**A website that teaches corporate finance with small interactive cards and real company data.**

[![CI](https://github.com/A-bv/openquant/actions/workflows/ci.yml/badge.svg)](https://github.com/A-bv/openquant/actions/workflows/ci.yml)
![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![React](https://img.shields.io/badge/React-Vite-61DAFB?logo=react&logoColor=black)
[![License: MIT](https://img.shields.io/badge/License-MIT-lightgrey)](LICENSE)

**[Open the live site](https://a-bv.github.io/openquant/).** Based on EPFL's Principles of Finance course. Free, with no account.

## About

Finance courses teach formulas that say if a stock is cheap or expensive. OpenQuant lets you try them, then shows how they did on real stocks.

They were tried on 50 large US stocks, from 2014 to 2024, and could value 33 of them. Only 44% of the stocks they called cheap beat the market. These results were calculated before recent fixes to the formulas. They need to be run again. See the [code and results](engine/backtest/).

The labs also show a value for a stock. It's what the formulas give for the numbers you choose, not advice.

## Features

- **[Cards](https://a-bv.github.io/openquant/):** learn one idea at a time, with a picture and a formula whose numbers you can move.
- **[Deal journey](https://a-bv.github.io/openquant/card1.html):** find out if money now is worth more than payments over time.
- **[Labs](https://a-bv.github.io/openquant/labs/):** type a US stock and see how much growth its price already expects.
- **[Reality check](https://a-bv.github.io/openquant/theory.html):** see how the theory did against ten years of real returns.

## Architecture

The project follows a layered architecture.

<p align="center">
  <a href="docs/architecture-dark.png">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="docs/architecture-dark.png">
      <img src="docs/architecture-light.png" width="100%" alt="Architecture diagram: the Course calculates with the Browser math. The Labs send requests to the API. The API asks the Engine for the results, gets company data from the Data loader and reads the results of the Backtest. The Backtest runs the Engine on past years, gets the accounts through the Data loader and the prices from the Public sources. The Data loader gets data from the Public sources over HTTPS.">
    </picture>
  </a>
  <br>
  <sub>Full size: <a href="docs/architecture-light.png">light</a> · <a href="docs/architecture-dark.png">dark</a></sub>
</p>

The main layers are **Presentation** (what the visitor sees), **API** (the door to the server), **Logic** (the finance formulas) and **Data** (where the numbers come from). The **Study** checks the theory against past years.

<details>
<summary><b>Built with</b></summary>

| Part | Name | Used for | From |
| --- | --- | --- | --- |
| Course | [KaTeX](https://katex.org) | showing the formulas | Community |
| Labs | [React](https://react.dev) | drawing the pages | Meta |
| Labs | [Recharts](https://recharts.org) | the charts | Community |
| Labs | [axios](https://axios-http.com) | the calls to the API | Community |
| API | [FastAPI](https://fastapi.tiangolo.com) | receiving the requests | Community |
| Engine | [NumPy](https://numpy.org), [pandas](https://pandas.pydata.org), [SciPy](https://scipy.org) | the calculations | Community |
| Data loader | [yfinance](https://github.com/ranaroussi/yfinance) | the stock prices | Community |
| Public sources | [SEC EDGAR](https://www.sec.gov/search-filings/edgar-application-programming-interfaces) | the companies' accounts | U.S. government |

</details>

<details>
<summary><b>Architecture alternatives</b></summary>

- **Everything on the server:** one set of formulas, but the Course would stop working whenever the server is down.
- **Everything in the browser:** no server to run, but the Labs would have to download and sort the companies' accounts there.
- **One repository per part:** smaller projects, but a change to a shared formula would have to be made in two of them.

</details>

<details>
<summary><b>Example workflow: analyzing a stock</b></summary>

1. The visitor types a stock's symbol in the **Labs**, e.g. AAPL.
2. The **Labs** send it to the **API**.
3. The **API** asks the **Data loader** for the company's accounts and prices. The **Data loader** uses its recent copy when it has one, and gets the rest from the **Public sources**.
4. The **API** gives them to the **Engine**, which works out how fast the company must grow to be worth today's price.
5. The **API** sends the results back. It also reads those of the **Backtest**.
6. The **Labs** show both, so the visitor sees how reliable the method was in the past.

</details>

## Technical choices

### The same formulas in two languages

The main formulas exist both in JavaScript, for the **Browser math**, and in Python, for the **Engine**.

- **How:** a test runs the JavaScript formulas and compares most of them with the Engine's.
- **Why:** the Course works without a server, and the test would show a difference with the Engine.
- **Not compared:** the sliders on the Labs' stock page and some Course examples, which use their own formulas.

### Tests from sample exams

Part of the Engine is checked against two sample finance exams from EPFL, a Swiss university.

- **How:** the tests give it the exam's numbers and compare its answer with the exam's.
- **Why:** the right answers come from outside the project.

### Clear failures

When a question has no answer, the engine usually says so instead of giving a number, e.g. for a return that can't be calculated.

- **Why:** a wrong number that looks right is worse than no number.

## Tests

- **Engine tests (pytest):** many of the formulas, the exam answers and the API, without the internet.
- **Formula tests (pytest, Node.js):** most of the browser's formulas give the same results as the engine's.
- **Site tests (pytest):** each page has its title, its menu and labels on its sliders.
- **CI:** GitHub Actions runs them all and the code checks on every push to main.

## Build & run

Requires Python 3.11 or later and Node.js 24.

```sh
git clone https://github.com/A-bv/openquant.git
cd openquant
make install
make serve        # the course, at http://localhost:5173
make engine-dev   # the labs and their API, at http://localhost:5173
```

Run `make test` for the tests, and `make engine-lint` for the code checks.

## Deploy

GitHub Actions publishes the site when the course or the labs change on main. The API runs on [Hugging Face](https://a-bv-openquant-api.hf.space/docs). After a quiet period, its first answer takes a few seconds.

## Author
Built and maintained by [A-bv](https://github.com/A-bv) · [LinkedIn](https://www.linkedin.com/in/bba4).

## License
MIT. See [LICENSE](LICENSE). The finance follows *Corporate Finance* by Berk and DeMarzo.
