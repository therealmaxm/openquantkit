"""CSV import/export for trades.

The CSV format is intentionally simple — see ``docs/csv-format.md``. Only
``symbol``, ``direction``, ``entry_price`` and ``exit_price`` are required.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from openquantkit.models import Trade

REQUIRED_COLUMNS = ("symbol", "direction", "entry_price", "exit_price")
OPTIONAL_DEFAULTS = {
    "size": 1.0,
    "stop_price": None,
    "entry_date": None,
    "exit_date": None,
    "fees": 0.0,
}


def _clean(value: object) -> object | None:
    """Convert pandas NaN/empty values to ``None``."""
    if value is None or (isinstance(value, float) and pd.isna(value)):
        return None
    if isinstance(value, str) and value.strip() == "":
        return None
    return value


def load_trades_csv(path: str | Path) -> list[Trade]:
    """Load trades from a CSV file.

    Args:
        path: Path to the CSV file.

    Returns:
        A list of :class:`~openquantkit.models.Trade` objects.

    Raises:
        FileNotFoundError: If the file does not exist.
        ValueError: If required columns are missing or any price is non-positive.
    """
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"CSV file not found: {path}")

    df = pd.read_csv(path)
    df.columns = [c.strip().lower() for c in df.columns]

    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(
            f"CSV is missing required column(s): {', '.join(missing)}. "
            f"Required columns are: {', '.join(REQUIRED_COLUMNS)}."
        )

    trades: list[Trade] = []
    for idx, row in df.iterrows():
        entry_price = float(row["entry_price"])
        exit_price = float(row["exit_price"])
        if entry_price <= 0:
            raise ValueError(
                f"Row {idx}: entry_price must be positive, got {entry_price}."
            )
        if exit_price <= 0:
            raise ValueError(
                f"Row {idx}: exit_price must be positive, got {exit_price}."
            )
        stop = _clean(row.get("stop_price"))
        trades.append(
            Trade(
                symbol=str(row["symbol"]),
                direction=str(row["direction"]),
                entry_price=entry_price,
                exit_price=exit_price,
                size=float(_clean(row.get("size")) or OPTIONAL_DEFAULTS["size"]),
                stop_price=float(stop) if stop is not None else None,
                entry_date=_clean(row.get("entry_date")),
                exit_date=_clean(row.get("exit_date")),
                fees=float(_clean(row.get("fees")) or OPTIONAL_DEFAULTS["fees"]),
            )
        )
    return trades


def export_trades_csv(trades: list[Trade], path: str | Path) -> None:
    """Write a list of trades back out to a CSV file.

    Includes computed ``pnl`` and ``r_multiple`` columns for convenience.
    """
    path = Path(path)
    records = []
    for t in trades:
        records.append(
            {
                "symbol": t.symbol,
                "direction": t.direction,
                "entry_price": t.entry_price,
                "stop_price": t.stop_price,
                "exit_price": t.exit_price,
                "size": t.size,
                "entry_date": t.entry_date,
                "exit_date": t.exit_date,
                "fees": t.fees,
                "pnl": t.pnl,
                "r_multiple": t.r_multiple,
            }
        )
    pd.DataFrame(records).to_csv(path, index=False)
