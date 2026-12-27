# OpenQuant

**A website that teaches corporate finance with small interactive cards and real company data.**

[![CI](https://github.com/A-bv/openquant/actions/workflows/ci.yml/badge.svg)](https://github.com/A-bv/openquant/actions/workflows/ci.yml)
![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![React](https://img.shields.io/badge/React-Vite-61DAFB?logo=react&logoColor=black)
[![License: MIT](https://img.shields.io/badge/License-MIT-lightgrey)](LICENSE)

**[Open the live site](https://a-bv.github.io/openquant/).** Based on EPFL's Principles of Finance course. Free, with no account.

## About

Finance courses teach formulas that say if a stock is cheap or expensive. OpenQuant lets you try them, then shows if they were right.

They were tested on large US stocks, from 2014 to 2024. Only 44% of the stocks they called cheap beat the market, and the ones they called expensive earned more. So the site shows what a price expects, and never says what a stock is worth.

The test started with 50 stocks, and 33 had enough data to be valued. See the [code and results](engine/backtest/).

## Features

- **[Cards](https://a-bv.github.io/openquant/):** learn one idea at a time, with a picture and a formula whose numbers you can move.
- **[Deal journey](https://a-bv.github.io/openquant/card1.html):** find out if money now is worth more than payments over time.
- **[Labs](https://a-bv.github.io/openquant/labs/):** type a US stock and see how much growth its price already expects.
- **[Reality check](https://a-bv.github.io/openquant/theory.html):** see how the theory did against ten years of real returns.

## Architecture

The project has two parts:

- **The course** runs entirely in the browser, so it needs no server.
- **The labs** are a React app. They ask a Python engine, through an API, for company reports from the SEC and prices from Yahoo Finance.

The [engine](engine/) can also be used alone, as a Python package.

## Technical choices

### Two versions of the same formulas

The cards calculate in JavaScript, and the engine in Python.

- **How:** a test runs the JavaScript formulas and compares most of them with the engine's.
- **Why:** the cards answer at once, and still give the same result as the engine.

### Formulas checked against exams

The engine is tested with the answers of two EPFL sample exams.

- **How:** each test takes the numbers of an exam question and expects its answer.
- **Why:** if a change breaks a formula, a test fails.

### Clear failures

When a question has no answer, the engine stops with an error, e.g. a return that can't be calculated.

- **Why:** a wrong number that looks right is worse than no number.

## Tests

- **Engine tests (pytest):** the formulas, the exam answers and the API, without the internet.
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
