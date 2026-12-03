from datetime import date

import yfinance as yf

TICKERS = ["AAPL", "MSFT", "NVDA", "GOOGL", "META", "AMZN", "TSLA", "JPM", "JNJ", "XOM"]

prices = yf.download(TICKERS, start="2010-01-01", end=date.today().isoformat(), auto_adjust=True, progress=False)

prices_long = (
    prices["Close"].reset_index()
    .melt(id_vars="Date", var_name="Ticker", value_name="Adj_Close")
    .dropna()
)
prices_long.to_csv("data/prices_long.csv", index=False)
print("Saved: data/prices_long.csv")

returns_long = prices_long.sort_values(["Ticker", "Date"]).copy()
returns_long["Daily_Return"] = returns_long.groupby("Ticker")["Adj_Close"].pct_change()
returns_long.to_csv("data/returns_long.csv", index=False)
print("Saved: data/returns_long.csv")
