# Investment Portfolio Analytics

This project tracks how a sample stock portfolio has performed over time. Python scripts download daily prices and build the data. A Tableau dashboard shows the results.

The holdings are made up for demo purposes. The prices come from Yahoo Finance.

## What it does

- Downloads daily adjusted closing prices for 10 stocks (AAPL, MSFT, NVDA, GOOGL, META, AMZN, TSLA, JPM, JNJ, XOM) from Yahoo Finance, starting in 2010.
- Creates a sample portfolio with random share counts and cost basis. A fixed random seed makes it the same every run.
- Joins holdings with prices and works out market value, cost, unrealized gain or loss, and cumulative return for each stock on each day.
- Saves daily returns for risk charts.

## Project layout

```
scripts/
  stock_prices.py        Downloads prices, saves prices and daily returns
  portfolio_holdings.py  Creates the sample holdings
  portfolio_prices.py    Joins holdings with prices and adds metrics
data/                    CSV files made by the scripts
Portfolio Dashboard.twbx Tableau workbook
```

## Setup

You need Python 3 and these packages:

```bash
pip install pandas numpy yfinance
```

To open the dashboard, you need Tableau Desktop or Tableau Reader.

## How to run

Run the scripts from the repo root, in this order:

```bash
python scripts/stock_prices.py
python scripts/portfolio_holdings.py
python scripts/portfolio_prices.py
```

The CSV files in `data/` are already included, so you can skip this step.

The dashboard does not read `data/` directly. The `.twbx` file has its own saved copy of the data, so it opens without running anything. To show new data in Tableau, point its `portfolio_prices` data source at `data/portfolio_prices.csv` and refresh.

## Data files

| File | What it has |
|------|-------------|
| `portfolio_holdings.csv` | Ticker, Shares, Cost_Basis, Sector |
| `prices_long.csv` | Date, Ticker, Adj_Close |
| `returns_long.csv` | Same as prices, plus Daily_Return |
| `portfolio_prices.csv` | Prices joined with holdings, plus Market_Value, Cost_Value, Unrealized_PnL, Unrealized_PnL_Pct, Cumulative_Return |

## Dashboard

The Tableau dashboard shows:

- Total portfolio value, total unrealized gain or loss, and ROI as of the latest date
- Portfolio value over time
- Biggest gains and losses by stock
- Allocation by sector

## Notes

- Past values apply today's holdings to past prices.
- Dividends, fees, and rebalancing are not included.

## Plans

These are not built yet:

- Risk views: volatility, rolling returns, drawdowns, risk vs return
- Portfolio optimization in Python (minimum variance, max Sharpe ratio, efficient frontier)
- A Tableau view to explore the optimized portfolios

## License

MIT. See `LICENSE`.
