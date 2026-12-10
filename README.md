# Pyhoo

[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![Checked with mypy](http://www.mypy-lang.org/static/mypy_badge.svg)](http://mypy-lang.org/)
[![Build Status](https://github.com/prouhard/pyhoo/actions/workflows/ci.yml/badge.svg?branch=master)](https://github.com/prouhard/pyhoo/actions/workflows/ci.yml)
[![codecov](https://codecov.io/gh/prouhard/pyhoo/branch/master/graph/badge.svg?token=6VJW1F01DL)](https://codecov.io/gh/prouhard/pyhoo)

_Yet another unofficial Yahoo Finance API library but with concurrent requests._

**Index**

1. [Installation](#installation)
1. [Usage](#usage)
   1. [Demo](#demo)
   1. [Parameters](#parameters)
1. [Troubleshooting](#troubleshooting)
1. [Contributing](#contributing)

## Installation

**Pyhoo requires Python >= 3.11**. Continuous integration tests Python 3.11 and 3.14.

```bash
pip install pyhoo
```

## Usage

### Demo

Pyhoo is **simple**:

```python
import datetime
import pyhoo

tickers = ['FB', 'AAPL', 'AMZN', 'GOOGL']
start = datetime.datetime(2020, 2, 1)
end = datetime.datetime(2020, 11, 2)

stock_prices = pyhoo.get('chart', tickers, start=start, end=end, granularity="1d")
financial_reports = pyhoo.get('fundamentals', tickers, start=start, end=end)
options = pyhoo.get('options', tickers, strikeMax=400.0)
```

The result of `pyhoo.get` is a formatted `pandas.DataFrame` (here for stock prices):

|     |  timestamp |   high |    low |   volume |   open |  close | adjclose | currency | symbol | exchangeName | instrumentType | regularMarketPrice | ... |
| --: | ---------: | -----: | -----: | -------: | -----: | -----: | -------: | :------- | :----- | :----------- | :------------- | -----------------: | --: |
|   0 | 1580481000 | 208.69 | 201.06 | 31359900 | 208.43 | 201.91 |   201.91 | USD      | FB     | NMS          | EQUITY         |             286.95 | ... |
|   1 | 1580740200 | 205.14 |  202.5 | 15510500 | 203.44 | 204.19 |   204.19 | USD      | FB     | NMS          | EQUITY         |             286.95 | ... |
|   2 | 1580826600 |  210.6 |  205.2 | 19628900 | 206.62 | 209.83 |   209.83 | USD      | FB     | NMS          | EQUITY         |             286.95 | ... |
|   3 | 1580913000 | 212.73 | 208.71 | 12538200 | 212.51 | 210.11 |   210.11 | USD      | FB     | NMS          | EQUITY         |             286.95 | ... |
|   4 | 1580999400 | 211.19 | 209.34 | 10567500 | 210.47 | 210.85 |   210.85 | USD      | FB     | NMS          | EQUITY         |             286.95 | ... |
|   5 |        ... |    ... |    ... |      ... |    ... |    ... |      ... | ...      | ...    | ...          | ...            |                ... | ... |

Pyhoo is **fast**, it uses concurrency to fire multiple requests at the same time. You can request all the tickers of the S&P500 in one shot.

Pyhoo is **still in development**, feel free to add more endpoints thanks to the `Config` object !

### Parameters

Currently, it supports three endpoints:

1. `chart`, for [OHLC](https://en.wikipedia.org/wiki/Open-high-low-close_chart) data, basically stock prices
1. `fundamentals`, for financial data about the firm, see the [list of available reports](pyhoo/data/fundamentals_type_options.txt)
1. `options`, for detailed information on each call and put at each strike on specific tickers

For each endpoint, you must specify a ticker or a list of tickers. Every ticker displayed in Yahoo Finance is valid.

Date parameters for all endpoints must be `datetime.datetime` objects. Naive datetimes use the machine's local timezone; timezone-aware datetimes retain their timezone when converted to Unix timestamps.

The available parameters for the `chart` enpoint are :

- `start` [datetime.datetime] (required): date and time from which to get the stock prices
- `end` [datetime.datetime] (required): exclusive end date and time for the stock prices
- `granularity` [str] (optional, defaults to `'1d`'): data granularity, must be one of `['1m', '2m', '5m', '15m', '30m', '1h', '1d', '5d', '1w', '1mo', '3mo']` (ex: `'1m'` gives minute by minute data)

The available parameters for the `fundamentals` enpoint are :

- `start` [datetime.datetime] (required): date and time from which to get the reports
- `end` [datetime.datetime] (required): end date and time for the reports
- `type` [list[str]] (defaults to all types): name of the financial report to get, see the [list of available reports](pyhoo/data/fundamentals_type_options.txt) for the full list. Each name must be prefixed with the specific frequency (`annual`, `monthly`, `quarterly`). Ex: to get annual diluted EPS and querterly gros profit -> [`annualDilutedEPS`, `quarterlyGrossProfit`].

The available parameters for the `options` enpoint are :

- `start` [datetime.datetime] (optional): date and time of the option emission
- `end` [datetime.datetime] (optional): date and time of the option expiration
- `strikeMax` [float] (optional): filter options with strike price above `strikeMax`
- `strikeMin` [float] (optional): filter options with strike price below `strikeMin`

By default, it retrieves every current option, regarding of its strike or expiration date.

## Troubleshooting

If running from a Jupyter Notebook, you may encounter the following error:

```python
RuntimeError: asyncio.run() cannot be called from a running event loop
```

This is because Jupyter Notebooks are running themselves in an event loop, and it is a known issue with `asyncio.run`.

There is a workaround, a bit hacky but gets the job done, using [nest_asyncio](https://github.com/erdewit/nest_asyncio).

```bash
pip install nest_asyncio
```

Then in the Notebook, before calling `pyhoo.get`:

```python
import nest_asyncio
nest_asyncio.apply()
```

And you should be ok !

## Contributing

Contributions are welcome !

Pyhoo uses [poetry](https://python-poetry.org) as package manager. You can find the installation instructions [here](https://python-poetry.org/docs/#installation).

It is recommended to install the virtual environment in the project folder if you use VSCode, to help the linter resolve imports:

```bash
poetry config virtualenvs.path --unset
poetry config virtualenvs.in-project true
```

Once Poetry is configured, you can install required dependencies with:

```bash
poetry install
```

The CI enforces strict typing, linting and coverage.
