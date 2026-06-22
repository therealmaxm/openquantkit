"""Core trade data model.

A :class:`Trade` is a single closed position. All performance math in
OpenQuantKit is derived from a list of these objects, so the properties here are
deliberately simple and pure — easy to read, easy to test.
"""

from __future__ import annotations

from dataclasses import dataclass

VALID_DIRECTIONS = ("long", "short")


@dataclass
class Trade:
    """A single closed trade.

    Attributes:
        symbol: Instrument ticker (e.g. ``"ES"``, ``"AAPL"``).
        direction: ``"long"`` or ``"short"``.
        entry_price: Price the position was opened at.
        exit_price: Price the position was closed at.
        size: Number of units / contracts. Defaults to ``1``.
        stop_price: Initial protective stop. Optional, but required to compute
            R-multiples for this trade.
        entry_date: ISO date string ``YYYY-MM-DD``. Optional.
        exit_date: ISO date string ``YYYY-MM-DD``. Optional.
        fees: Total fees/commissions for the trade. Defaults to ``0``.
    """

    symbol: str
    direction: str
    entry_price: float
    exit_price: float
    size: float = 1.0
    stop_price: float | None = None
    entry_date: str | None = None
    exit_date: str | None = None
    fees: float = 0.0

    def __post_init__(self) -> None:
        self.direction = str(self.direction).strip().lower()
        if self.direction not in VALID_DIRECTIONS:
            raise ValueError(f"direction must be one of {VALID_DIRECTIONS}, got {self.direction!r}")
        if self.size <= 0:
            raise ValueError(f"size must be positive, got {self.size}")

    @property
    def sign(self) -> int:
        """+1 for a long trade, -1 for a short trade."""
        return 1 if self.direction == "long" else -1

    @property
    def pnl(self) -> float:
        """Net profit/loss in account currency, after fees."""
        gross = (self.exit_price - self.entry_price) * self.size * self.sign
        return gross - self.fees

    @property
    def risk_per_unit(self) -> float | None:
        """Initial risk per unit (entry-to-stop distance), if a stop is set."""
        if self.stop_price is None:
            return None
        return abs(self.entry_price - self.stop_price)

    @property
    def initial_risk(self) -> float | None:
        """Total initial dollar risk for the position, if a stop is set."""
        rpu = self.risk_per_unit
        if rpu is None:
            return None
        return rpu * self.size

    @property
    def r_multiple(self) -> float | None:
        """Result expressed in units of initial risk (R), if a stop is set."""
        risk = self.initial_risk
        if risk is None or risk == 0:
            return None
        return self.pnl / risk

    @property
    def is_win(self) -> bool:
        """True if the trade made money (P&L strictly greater than zero)."""
        return self.pnl > 0

    @property
    def is_loss(self) -> bool:
        """True if the trade lost money (P&L strictly less than zero)."""
        return self.pnl < 0
