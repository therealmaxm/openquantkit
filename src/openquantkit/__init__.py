"""OpenQuantKit — transparent backtesting & trading performance analytics.

Educational software, not financial advice.
"""

from openquantkit.backtest import BacktestResult, run_backtest
from openquantkit.importer import export_trades_csv, load_trades_csv
from openquantkit.metrics import PerformanceSummary, compute_metrics
from openquantkit.models import Trade
from openquantkit.risk import position_size, r_multiple, risk_amount

__version__ = "0.1.0"

__all__ = [
    "Trade",
    "load_trades_csv",
    "export_trades_csv",
    "compute_metrics",
    "PerformanceSummary",
    "run_backtest",
    "BacktestResult",
    "position_size",
    "risk_amount",
    "r_multiple",
    "__version__",
]
