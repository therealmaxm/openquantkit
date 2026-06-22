# OpenQuantKit Roadmap

This roadmap is intentionally public so contributors and users can see where the
project is headed. Dates are targets, not promises — this is an early-stage,
community-maintained project.

> ⚠️ Educational software, not financial advice.

## ✅ v0.1.0 — MVP (current)
Core analytics from a CSV of trades.
- Trade data model + CSV import/export
- Risk per trade and R-multiple calculation
- Core metrics: win rate, profit factor, expectancy, net R, max drawdown,
  average win/loss, max losing streak
- Command-line interface
- Tests and examples

## 🔜 v0.2.0 — Charts & Reports
Make results visual and shareable.
- Equity curve and drawdown charts (matplotlib)
- R-multiple distribution histogram
- HTML / Markdown report export
- Trade journal (notes, tags, setups)

## 🧭 v0.3.0 — Walk-Forward Testing
Move from summary stats to honest validation.
- Train/test split and walk-forward windows
- Out-of-sample performance comparison
- Rolling metrics over time

## 🧩 v0.4.0 — Strategy Modules
Pluggable, testable strategy framework.
- Strategy base class and signal interface
- A few reference strategies (moving-average crossover, breakout)
- Parameter sweeps / simple optimization

## 🚀 v1.0.0 — Stable Toolkit
Production-quality, documented, packaged.
- Stable, documented public API
- PyPI release
- Optional Nasdaq / S&P 500 futures workflows
- Databento-style historical data integration (adapter pattern)
- Full docs site

## Ideas / Backlog
- Polars backend option for large datasets
- Monte Carlo simulation of trade sequences
- Position sizing models (Kelly, fixed-fractional)
- Web dashboard (separate sub-project)

Have an idea? [Open an issue](https://github.com/Therealmaxm/openquantkit/issues).
