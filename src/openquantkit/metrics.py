"""Performance metrics.

Everything here is computed from a list of :class:`~openquantkit.models.Trade`
objects, assumed to be in chronological order (earliest first). Each formula is
documented so the results are fully auditable — see also
``docs/metrics-explained.md``.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from openquantkit.models import Trade


def _money(value: float) -> str:
    """Format a currency value with the sign before the dollar sign (-$33.20)."""
    sign = "-" if value < 0 else ""
    return f"{sign}${abs(value):,.2f}"


@dataclass
class PerformanceSummary:
    """Aggregated performance statistics for a set of trades."""

    total_trades: int
    wins: int
    losses: int
    win_rate: float
    average_win: float
    average_loss: float
    profit_factor: float
    expectancy_r: float
    net_r: float
    net_pnl: float
    max_drawdown: float
    max_losing_streak: int

    def as_dict(self) -> dict[str, float | int | None]:
        """Return a copy with an infinite profit factor represented as JSON null."""
        result = self.__dict__.copy()
        if math.isinf(self.profit_factor):
            result["profit_factor"] = None
        return result

    def __str__(self) -> str:
        line = "─" * 38
        pf = "∞" if math.isinf(self.profit_factor) else f"{self.profit_factor:.2f}"
        return (
            "\n📈 OpenQuantKit — Performance Summary\n"
            f"{line}\n"
            f"Total trades        {self.total_trades}\n"
            f"Wins / Losses       {self.wins} / {self.losses}\n"
            f"Win rate            {self.win_rate * 100:.2f}%\n"
            f"Average win         {_money(self.average_win)}\n"
            f"Average loss        {_money(self.average_loss)}\n"
            f"Profit factor       {pf}\n"
            f"Expectancy          {self.expectancy_r:+.2f} R\n"
            f"Net R               {self.net_r:+.2f} R\n"
            f"Net P&L             {_money(self.net_pnl)}\n"
            f"Max drawdown        {_money(self.max_drawdown)}\n"
            f"Max losing streak   {self.max_losing_streak}\n"
            f"{line}"
        )


def max_drawdown(pnls: list[float]) -> float:
    """Largest peak-to-trough drop of the cumulative equity curve.

    Returned as a non-positive number (a loss). ``0.0`` means equity never
    dropped below a prior peak.

    Args:
        pnls: Per-trade P&L values in chronological order.
    """
    equity = 0.0
    peak = 0.0
    worst = 0.0
    for pnl in pnls:
        equity += pnl
        peak = max(peak, equity)
        worst = min(worst, equity - peak)
    return worst


def max_losing_streak(trades: list[Trade]) -> int:
    """Longest run of consecutive losing trades."""
    longest = 0
    current = 0
    for trade in trades:
        if trade.is_loss:
            current += 1
            longest = max(longest, current)
        else:
            current = 0
    return longest


def compute_metrics(trades: list[Trade]) -> PerformanceSummary:
    """Compute a full :class:`PerformanceSummary` from a list of trades.

    Trades are assumed to be in chronological order. R-based metrics
    (``expectancy_r``, ``net_r``) are averaged/summed only over trades that have
    a defined initial risk (i.e. a stop price).
    """
    total = len(trades)
    if total == 0:
        raise ValueError("Cannot compute metrics on an empty list of trades.")

    pnls = [t.pnl for t in trades]
    winners = [p for p in pnls if p > 0]
    losers = [p for p in pnls if p < 0]

    wins = len(winners)
    losses = len(losers)

    gross_profit = sum(winners)
    gross_loss = abs(sum(losers))

    if gross_loss == 0:
        profit_factor = math.inf if gross_profit > 0 else 0.0
    else:
        profit_factor = gross_profit / gross_loss

    r_values = [t.r_multiple for t in trades if t.r_multiple is not None]
    expectancy_r = sum(r_values) / len(r_values) if r_values else 0.0
    net_r = sum(r_values)

    return PerformanceSummary(
        total_trades=total,
        wins=wins,
        losses=losses,
        win_rate=wins / total,
        average_win=gross_profit / wins if wins else 0.0,
        average_loss=sum(losers) / losses if losses else 0.0,
        profit_factor=profit_factor,
        expectancy_r=expectancy_r,
        net_r=net_r,
        net_pnl=sum(pnls),
        max_drawdown=max_drawdown(pnls),
        max_losing_streak=max_losing_streak(trades),
    )
