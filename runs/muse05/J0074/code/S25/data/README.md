# Data

The backtest expects **1-minute OHLCV bars for SPY** as monthly CSV files in:

```
data/raw/SPY/*.csv
```

All `*.csv` files in that folder are concatenated and sorted by timestamp at load
time (`src/zarattini_intraday_momentum.py -> load_iqfeed_1min`), so you can split the
history across as many files as you like (e.g. one per month).

## Expected schema

Each file must have this header and column order:

| column      | type     | notes                                              |
|-------------|----------|----------------------------------------------------|
| `timestamp` | datetime | e.g. `2015-01-02 09:30:00`, parsed with `parse_dates` |
| `open`      | float    | bar open                                           |
| `high`      | float    | bar high                                           |
| `low`       | float    | bar low                                            |
| `close`     | float    | bar close                                          |
| `volume`    | int      | bar volume                                         |

See [`raw/SPY/SAMPLE_SPY_1min.csv`](raw/SPY/SAMPLE_SPY_1min.csv) for a five-row example.
The loader filters bars to regular market hours (09:30–15:59 ET), so timestamps
should be in US Eastern Time.

## Why the real data is not included

The results in the paper use **1-minute SPY data from IQFeed (DTN)**, covering
January 2015 – March 2026. That data is licensed from a commercial vendor and
**cannot be redistributed**, so it is git-ignored and not part of this repository.

To reproduce the results you need your own 1-minute SPY history. Any vendor works
as long as you output the schema above — IQFeed, Polygon, Databento, Alpaca, or
Interactive Brokers historical data are all fine. Minor differences in a vendor's
bar construction (tick inclusion, timestamp convention) can produce small
deviations from the published numbers; this is noted in the paper's limitations.
