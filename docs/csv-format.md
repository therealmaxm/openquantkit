# CSV Format

OpenQuantKit reads a plain CSV where **each row is one closed trade**.

## Columns

| Column        | Required | Type   | Default | Description                                     |
| ------------- | -------- | ------ | ------- | ----------------------------------------------- |
| `symbol`      | ✅       | text   | —       | Instrument ticker, e.g. `ES`, `NQ`, `AAPL`.     |
| `direction`   | ✅       | text   | —       | `long` or `short` (case-insensitive).           |
| `entry_price` | ✅       | number | —       | Price you entered at.                           |
| `exit_price`  | ✅       | number | —       | Price you exited at.                            |
| `stop_price`  | ➖       | number | _none_  | Initial stop. **Required for R-multiple metrics.** |
| `size`        | ➖       | number | `1`     | Units / contracts / shares.                     |
| `entry_date`  | ➖       | date   | _none_  | ISO format `YYYY-MM-DD`.                         |
| `exit_date`   | ➖       | date   | _none_  | ISO format `YYYY-MM-DD`.                         |
| `fees`        | ➖       | number | `0`     | Total commissions/fees for the trade.           |

Column headers are case-insensitive and may appear in any order. Extra columns
are ignored, so you can keep your own notes in the file.

## Minimal example

The smallest valid file uses only the four required columns:

```csv
symbol,direction,entry_price,exit_price
AAPL,long,190.0,196.5
TSLA,short,250.0,243.0
```

This computes P&L-based metrics (win rate, profit factor, drawdown, streaks) but
**not** R-multiples, because there's no stop.

## Full example

```csv
symbol,direction,entry_price,stop_price,exit_price,size,entry_date,exit_date,fees
ES,long,5000,4990,5030,1,2026-01-02,2026-01-02,2.5
NQ,short,17500,17560,17400,1,2026-01-03,2026-01-03,2.5
AAPL,long,190.0,187.0,196.5,10,2026-01-05,2026-01-08,0
```

## How values are interpreted

- **P&L** = `(exit_price − entry_price) × size × direction − fees`, where
  `direction` is `+1` for long and `−1` for short.
- **Initial risk** = `|entry_price − stop_price| × size` (only if a stop is set).
- **R-multiple** = `P&L ÷ initial risk`.

## Ordering & dates

Trades are processed **in the order they appear in the file**, which is assumed
to be chronological (earliest first). Drawdown and losing-streak metrics depend
on this order, so sort your file by date before analyzing if needed.

## Empty / missing values

Leave optional cells blank to use their defaults. A blank `stop_price` simply
disables R-multiple metrics for that row — everything else still works.

```csv
symbol,direction,entry_price,stop_price,exit_price
AAPL,long,190.0,,196.5
```
