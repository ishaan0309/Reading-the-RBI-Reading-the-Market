# Week 3 Data

The notebook downloads prices with `yfinance`, from 2015. If a download fails, it automatically uses the backup file `close_prices.csv` in this folder.

| Name | Ticker |
|---|---|
| Nifty 50 | `^NSEI` |
| S&P 500 | `^GSPC` |
| Bank | `^NSEBANK` |
| Auto | `^CNXAUTO` |
| Realty | `^CNXREALTY` |
| IT | `^CNXIT` |
| FMCG | `^CNXFMCG` |

RBI dates come from `week2/data/rbi_policy_dates.csv`.

## Backup file

`close_prices.csv` has one column per ticker (closing prices) and a `Date` index. Different markets close on different days, so some cells are empty. The notebook drops the empty values for each ticker.

## Creating the backup file (mentor)

```bash
cd week3/data
pip install yfinance pandas
python download_data.py
```

Open the result, check that every column has roughly 2,800 values, and push it to the repo. If a sector ticker returns little or nothing, remove it from `download_data.py`, from the notebook and from this table, and tell your mentees.
