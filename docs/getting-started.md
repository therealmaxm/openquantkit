# Getting Started

This guide takes you from zero to your first performance report in a few minutes.

> ⚠️ OpenQuantKit is educational software, not financial advice.

## 1. Requirements

- Python **3.11 or newer**
- macOS, Linux, or Windows

Check your version:

```bash
python3 --version
```

## 2. Install

```bash
git clone https://github.com/Therealmaxm/openquantkit.git
cd openquantkit

python3 -m venv .venv
source .venv/bin/activate     # macOS / Linux
# .venv\Scripts\activate      # Windows PowerShell

pip install -e .
```

## 3. Analyze the sample data

OpenQuantKit ships with an example file so you can try it immediately:

```bash
openquantkit analyze examples/sample_trades.csv
```

You'll see a performance summary printed to your terminal.

## 4. Analyze your own trades

1. Export your trades to a CSV.
2. Match the [CSV format](csv-format.md) (only 4 columns are required).
3. Run:

```bash
openquantkit analyze path/to/your_trades.csv
```

## 5. Use it from Python

```python
from openquantkit import load_trades_csv, run_backtest

trades = load_trades_csv("examples/sample_trades.csv")
result = run_backtest(trades)

print(result.summary)            # formatted report
print(result.summary.win_rate)   # raw number you can use in code
print(result.equity_curve)       # cumulative P&L after each trade
```

See [`examples/basic_usage.py`](../examples/basic_usage.py) for a complete script.

## 6. Plan a trade's size

Before you take a trade, size it by risk:

```bash
openquantkit size --account 25000 --risk 1 --entry 5100 --stop 5085
```

Read more in [risk-management.md](risk-management.md).

## Next steps

- Understand every number: [metrics-explained.md](metrics-explained.md)
- See what's coming: [roadmap.md](roadmap.md)
- Want to contribute? [CONTRIBUTING.md](../CONTRIBUTING.md)
