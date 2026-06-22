"""Risk-management helpers.

These are standalone functions (independent of the :class:`~openquantkit.models.Trade`
model) so they can be used for planning a trade *before* it happens, not just
analyzing one after.
"""

from __future__ import annotations


def risk_amount(account_balance: float, risk_pct: float) -> float:
    """Dollar amount to risk on a single trade.

    Args:
        account_balance: Total account equity.
        risk_pct: Fraction of the account to risk, e.g. ``0.01`` for 1%.

    Returns:
        The dollar amount at risk.
    """
    if account_balance < 0:
        raise ValueError("account_balance cannot be negative")
    if not 0 <= risk_pct <= 1:
        raise ValueError("risk_pct must be between 0 and 1 (e.g. 0.01 for 1%)")
    return account_balance * risk_pct


def position_size(
    account_balance: float,
    risk_pct: float,
    entry_price: float,
    stop_price: float,
) -> float:
    """Number of units to trade given a fixed-fractional risk model.

    Position size = (dollars at risk) / (per-unit risk).

    Args:
        account_balance: Total account equity.
        risk_pct: Fraction of the account to risk (e.g. ``0.01`` for 1%).
        entry_price: Planned entry price.
        stop_price: Planned protective stop price.

    Returns:
        The number of units/contracts to trade (unrounded — round down to
        respect your max risk).
    """
    per_unit_risk = abs(entry_price - stop_price)
    if per_unit_risk == 0:
        raise ValueError("entry_price and stop_price cannot be equal (no defined risk)")
    return risk_amount(account_balance, risk_pct) / per_unit_risk


def r_multiple(pnl: float, initial_risk: float) -> float:
    """Express a result in units of initial risk (R).

    Args:
        pnl: Realized profit/loss in account currency.
        initial_risk: Dollar amount that was initially at risk.

    Returns:
        The R-multiple (e.g. ``2.0`` means the trade made twice what was risked).
    """
    if initial_risk <= 0:
        raise ValueError("initial_risk must be positive")
    return pnl / initial_risk
