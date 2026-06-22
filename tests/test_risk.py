import pytest

from openquantkit.models import Trade
from openquantkit.risk import position_size, r_multiple, risk_amount


def test_risk_amount():
    assert risk_amount(10_000, 0.01) == 100.0
    assert risk_amount(25_000, 0.02) == 500.0


def test_risk_amount_rejects_bad_pct():
    with pytest.raises(ValueError):
        risk_amount(10_000, 1.5)


def test_position_size():
    # Risk $100, 10 points of risk per unit -> 10 units
    assert position_size(10_000, 0.01, entry_price=5000, stop_price=4990) == 10.0


def test_position_size_zero_risk_raises():
    with pytest.raises(ValueError):
        position_size(10_000, 0.01, entry_price=5000, stop_price=5000)


def test_r_multiple_helper():
    assert r_multiple(200, 100) == 2.0
    assert r_multiple(-100, 100) == -1.0


def test_trade_r_multiple_long():
    # entry 100, stop 90 -> risk 10/unit; exit 120 -> +20/unit -> 2R
    t = Trade(symbol="X", direction="long", entry_price=100, stop_price=90, exit_price=120, size=1)
    assert t.r_multiple == pytest.approx(2.0)


def test_trade_r_multiple_short():
    # short entry 100, stop 110 -> risk 10/unit; exit 80 -> +20/unit -> 2R
    t = Trade(symbol="X", direction="short", entry_price=100, stop_price=110, exit_price=80, size=1)
    assert t.r_multiple == pytest.approx(2.0)


def test_trade_without_stop_has_no_r():
    t = Trade(symbol="X", direction="long", entry_price=100, exit_price=120)
    assert t.r_multiple is None
