import numpy as np
import pandas as pd

np.random.seed(2026)

# ticker: (cost basis low, cost basis high, sector)
holdings = {
    "AAPL": (100, 180, "Technology"),
    "MSFT": (180, 350, "Technology"),
    "NVDA": (150, 500, "Technology"),
    "GOOGL": (1000, 1600, "Communication Services"),
    "META": (150, 350, "Communication Services"),
    "AMZN": (2000, 3500, "Consumer Discretionary"),
    "TSLA": (400, 900, "Consumer Discretionary"),
    "JPM": (120, 200, "Financials"),
    "JNJ": (130, 190, "Healthcare"),
    "XOM": (60, 120, "Energy"),
}

portfolio = pd.DataFrame({
    "Ticker": list(holdings),
    "Shares": np.random.randint(5, 30, size=len(holdings)),
    "Cost_Basis": [np.random.randint(lo, hi) for lo, hi, _ in holdings.values()],
    "Sector": [sector for _, _, sector in holdings.values()],
})

portfolio.to_csv("data/portfolio_holdings.csv", index=False)
print("Saved: data/portfolio_holdings.csv")
