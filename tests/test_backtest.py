import pytest

from openquantkit.backtest import run_backtest
from openquantkit.models import Trade


def _t(entry, exit_, stop=90):
    return Trade(symbol="T", direction="long", entry_price=entry, stop_price=stop, exit_price=exit_)


def test_run_backtest_equity_curve():
    trades = [_t(100, 120), _t(100, 90), _t(100, 110)]  # +20, -10, +10
    result = run_backtest(trades)

    assert result.equity_curve == pytest.approx([0.0, 20.0, 10.0, 20.0])
    assert result.summary.net_pnl == pytest.approx(20.0)
    assert result.trades is trades


def test_run_backtest_str_contains_summary():
    result = run_backtest([_t(100, 120)])
    text = str(result)
    assert "Performance Summary" in text
    assert "Total trades" in text
