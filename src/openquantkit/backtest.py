"""Backtest result summary.

In v0.1 this wraps a closed-trade history into a tidy result object with the
performance summary and the cumulative equity curve. Future versions
(see ROADMAP) will add strategy execution and walk-forward analysis.
"""

from __future__ import annotations

from dataclasses import dataclass

from openquantkit.metrics import PerformanceSummary, compute_metrics
from openquantkit.models import Trade


@dataclass
class BacktestResult:
    """The outcome of analyzing a set of trades."""

    trades: list[Trade]
    summary: PerformanceSummary
    equity_curve: list[float]

    def __str__(self) -> str:
        return str(self.summary)


def run_backtest(trades: list[Trade]) -> BacktestResult:
    """Analyze a list of (chronological) trades into a :class:`BacktestResult`.

    Args:
        trades: Closed trades in chronological order.

    Returns:
        A :class:`BacktestResult` with summary metrics and an equity curve
        (cumulative P&L, starting at 0 before the first trade).
    """
    summary = compute_metrics(trades)

    equity_curve = [0.0]
    running = 0.0
    for trade in trades:
        running += trade.pnl
        equity_curve.append(running)

    return BacktestResult(trades=trades, summary=summary, equity_curve=equity_curve)
