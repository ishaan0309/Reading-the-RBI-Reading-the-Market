"""Download closing prices for the Week 3 tickers and save them as one backup CSV."""
import pandas as pd
import yfinance as yf

TICKERS = ["^NSEI", "^GSPC", "^NSEBANK", "^CNXAUTO", "^CNXREALTY", "^CNXIT", "^CNXFMCG"]

closes = {}
for ticker in TICKERS:
    df = yf.download(ticker, start="2015-01-01", auto_adjust=False, progress=False)
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    closes[ticker] = df["Close"].dropna()
    print(f"{ticker:12s} {len(closes[ticker]):5d} values", end="")
    if len(closes[ticker]):
        print(f"   {closes[ticker].index.min().date()} to {closes[ticker].index.max().date()}")
    else:
        print("   EMPTY - check this ticker")

out = pd.DataFrame(closes)
out.index.name = "Date"
out.to_csv("close_prices.csv")
print("Saved close_prices.csv with", out.shape[0], "rows and", out.shape[1], "columns")
