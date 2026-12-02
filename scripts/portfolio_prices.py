import pandas as pd

portfolio = pd.read_csv("data/portfolio_holdings.csv")
prices_long = pd.read_csv("data/prices_long.csv", parse_dates=["Date"])

for df in (portfolio, prices_long):
    df["Ticker"] = df["Ticker"].astype(str).str.upper().str.strip()

for col in ("Shares", "Cost_Basis"):
    portfolio[col] = pd.to_numeric(portfolio[col], errors="coerce")
prices_long["Adj_Close"] = pd.to_numeric(prices_long["Adj_Close"], errors="coerce")

# Drop rows missing key values. Don't fill prices with 0.
portfolio = portfolio.dropna(subset=["Ticker", "Shares", "Cost_Basis"])
prices_long = prices_long.dropna(subset=["Date", "Ticker", "Adj_Close"])

df = prices_long.merge(portfolio, on="Ticker", how="inner")
df["Market_Value"] = df["Shares"] * df["Adj_Close"]
df["Cost_Value"] = df["Shares"] * df["Cost_Basis"]
df["Unrealized_PnL"] = df["Market_Value"] - df["Cost_Value"]
df["Unrealized_PnL_Pct"] = df["Unrealized_PnL"] / df["Cost_Value"]

df = df.sort_values(["Ticker", "Date"])
df["Cumulative_Return"] = df.groupby("Ticker")["Adj_Close"].transform(lambda s: s / s.iloc[0] - 1)

df.to_csv("data/portfolio_prices.csv", index=False)
print("Saved: data/portfolio_prices.csv")
print("Date range:", df["Date"].min(), "to", df["Date"].max())
