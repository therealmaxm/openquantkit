<div align="center">

# 📈 OpenQuantKit

### A lightweight, transparent Python toolkit for backtesting strategies and analyzing trading performance.

[![tests](https://github.com/Therealmaxm/openquantkit/actions/workflows/tests.yml/badge.svg)](https://github.com/Therealmaxm/openquantkit/actions/workflows/tests.yml)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Code style: ruff](https://img.shields.io/badge/code%20style-ruff-000000.svg)](https://github.com/astral-sh/ruff)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

</div>

---

## Overview

**OpenQuantKit** helps retail traders and developers turn a simple CSV of trades
into honest, well-documented performance analytics. No black boxes, no signals
to sell — just transparent math you can read, test, and trust.

Point it at your trade history and get the metrics that actually matter:
R-multiples, win rate, profit factor, expectancy, max drawdown, and more.

> ⚠️ **Disclaimer:** OpenQuantKit is **educational software, not financial
> advice.** It does not execute trades or connect to any brokerage. Past
> performance does not guarantee future results. Trade at your own risk.

## Who is it for?

- 🧑‍💻 **Developers** who want a clean, hackable base for backtesting experiments.
- 📊 **Retail traders** who want to analyze their journal beyond a spreadsheet.
- 🎓 **Learners** who want to understand *how* trading metrics are actually computed.

## Features

- ✅ **Trade data model** — a clear, typed representation of a trade.
- 📥 **CSV import / export** — bring your trade history in and out easily.
- 🛡️ **Risk calculator** — position sizing and risk-per-trade helpers.
- 🔢 **R-multiple analysis** — normalize results by initial risk.
- 📈 **Performance metrics** — win rate, profit factor, expectancy, net R,
  max drawdown, average win/loss, and max losing streak.
- 🧾 **Backtest summary** — a clean, readable performance report.
- ⌨️ **Command-line interface** — analyze a CSV in one command.
- 🧪 **Tested** — core math is covered by `pytest`.

## Demo

```
$ openquantkit analyze examples/sample_trades.csv

📈 OpenQuantKit — Performance Summary
──────────────────────────────────────
Total trades        12
Wins / Losses       7 / 5
Win rate            58.33%
Average win         $66.79
Average loss        -$33.20
Profit factor       2.82
Expectancy          +0.77 R
Net R               +9.20 R
Net P&L             $301.50
Max drawdown        -$73.50
Max losing streak   2
──────────────────────────────────────
```

> 📷 *Charts and a visual report are coming in v0.2.0 — see the [Roadmap](#roadmap).*

## Installation

Requires **Python 3.11+**.

```bash
# Clone the repository
git clone https://github.com/Therealmaxm/openquantkit.git
cd openquantkit

# Create a virtual environment
python3 -m venv .venv
source .venv/bin/activate   # macOS / Linux

# Install
pip install -e .
```

For development (tests + linting):

```bash
pip install -e ".[dev]"
```

## Quick start

### Command line

```bash
openquantkit analyze examples/sample_trades.csv
```

### Python

```python
from openquantkit import load_trades_csv, compute_metrics

trades = load_trades_csv("examples/sample_trades.csv")
summary = compute_metrics(trades)

print(summary.win_rate)       # 0.5833...
print(summary.profit_factor)  # 2.51
print(summary)                # full formatted report
```

## CSV format

OpenQuantKit reads a simple CSV. Required columns are `symbol`, `direction`,
`entry_price`, and `exit_price`. Provide `stop_price` to unlock R-multiple
metrics.

```csv
symbol,direction,entry_price,stop_price,exit_price,size,entry_date,exit_date,fees
ES,long,5000,4990,5030,1,2026-01-02,2026-01-02,2.5
NQ,short,17500,17560,17400,1,2026-01-03,2026-01-03,2.5
AAPL,long,190.0,187.0,196.5,10,2026-01-05,2026-01-08,0
```

| Column        | Required | Description                                   |
| ------------- | -------- | --------------------------------------------- |
| `symbol`      | ✅       | Instrument ticker                             |
| `direction`   | ✅       | `long` or `short`                             |
| `entry_price` | ✅       | Price you entered at                          |
| `exit_price`  | ✅       | Price you exited at                           |
| `stop_price`  | ➖       | Initial stop — required for R-multiple metrics |
| `size`        | ➖       | Units / contracts (default `1`)               |
| `entry_date`  | ➖       | ISO date `YYYY-MM-DD`                          |
| `exit_date`   | ➖       | ISO date `YYYY-MM-DD`                          |
| `fees`        | ➖       | Total fees for the trade (default `0`)         |

See [docs/csv-format.md](docs/csv-format.md) for full details.

## Example output metrics

| Metric            | Meaning                                              |
| ----------------- | ---------------------------------------------------- |
| Total trades      | Number of closed trades                              |
| Wins / Losses     | Profitable vs. losing trades                         |
| Win rate          | Wins ÷ total trades                                  |
| Average win/loss  | Mean P&L of winners / losers                         |
| Profit factor     | Gross profit ÷ gross loss                            |
| Expectancy        | Average R-multiple per trade                         |
| Net R             | Sum of all R-multiples                               |
| Max drawdown      | Largest peak-to-trough drop in equity               |
| Max losing streak | Longest run of consecutive losing trades            |

Every formula is documented in [docs/metrics-explained.md](docs/metrics-explained.md).

## Roadmap

| Version    | Theme                  |
| ---------- | ---------------------- |
| **v0.1.0** | MVP — core analytics ✅ |
| v0.2.0     | Charts & reports       |
| v0.3.0     | Walk-forward testing   |
| v0.4.0     | Strategy modules       |
| v1.0.0     | Stable toolkit + PyPI  |

Full details in [ROADMAP.md](ROADMAP.md).

## Contributing

Contributions are welcome and appreciated! Whether it's a bug report, a doc fix,
or a new metric, please read [CONTRIBUTING.md](CONTRIBUTING.md) to get started.
Look for issues labeled [`good first issue`](https://github.com/Therealmaxm/openquantkit/labels/good%20first%20issue).

This project follows a [Code of Conduct](CODE_OF_CONDUCT.md).

## License

Distributed under the **MIT License**. See [LICENSE](LICENSE) for details.

---

<div align="center">

Built and maintained by [@Therealmaxm](https://github.com/Therealmaxm).
⭐ Star the repo if you find it useful — it genuinely helps.

</div>
