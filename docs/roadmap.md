# Roadmap (Docs)

This is a reader-friendly view of the roadmap. The canonical, always-current
version lives in [ROADMAP.md](../ROADMAP.md) at the repo root.

> ⚠️ Educational software, not financial advice. Dates are targets, not promises.

## Where we are: v0.1.0 (MVP) ✅

You can already:
- Model trades and import/export them via CSV
- Compute the core metrics (win rate, profit factor, expectancy, net R,
  drawdown, average win/loss, max losing streak)
- Size positions by risk
- Run it all from the command line

## What's next

### v0.2.0 — Charts & Reports
Turn numbers into pictures. Equity curve, drawdown chart, and R-multiple
histogram via matplotlib, plus exportable HTML/Markdown reports and a fuller
trade journal.

### v0.3.0 — Walk-Forward Testing
Honest validation. Split data into in-sample/out-of-sample windows and compare
performance, so results aren't just curve-fit to the past.

### v0.4.0 — Strategy Modules
A small, pluggable strategy framework with reference strategies (e.g.
moving-average crossover, breakout) and simple parameter sweeps.

### v1.0.0 — Stable Toolkit
A documented, stable public API published to PyPI, with optional Nasdaq/S&P 500
futures workflows and a Databento-style historical data adapter.

## How to influence the roadmap

- 👍 React to existing [issues](https://github.com/Therealmaxm/openquantkit/issues)
  to signal what matters to you.
- 💡 Open a feature request with your use case.
- 🛠️ Pick up a `good first issue` and contribute directly.

Community input genuinely shapes what gets built next.
