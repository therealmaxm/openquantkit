import json
import math

import pytest

from openquantkit.metrics import compute_metrics, max_drawdown, max_losing_streak
from openquantkit.models import Trade


def _trade(pnl_direction, entry, exit_, stop=None, direction="long", size=1):
    return Trade(
        symbol="T",
        direction=direction,
        entry_price=entry,
        exit_price=exit_,
        stop_price=stop,
        size=size,
    )


def test_compute_metrics_basic():
    trades = [
        _trade(None, 100, 120, stop=90),  # +20 (2R)
        _trade(None, 100, 90, stop=90),  # -10 (-1R)
        _trade(None, 100, 110, stop=90),  # +10 (1R)
    ]
    s = compute_metrics(trades)
    assert s.total_trades == 3
    assert s.wins == 2
    assert s.losses == 1
    assert s.win_rate == pytest.approx(2 / 3)
    assert s.average_win == pytest.approx(15.0)  # (20 + 10) / 2
    assert s.average_loss == pytest.approx(-10.0)
    assert s.profit_factor == pytest.approx(3.0)  # 30 / 10
    assert s.net_r == pytest.approx(2.0)  # 2 - 1 + 1
    assert s.expectancy_r == pytest.approx(2 / 3)
    assert s.net_pnl == pytest.approx(20.0)


def test_profit_factor_infinite_when_no_losses():
    trades = [_trade(None, 100, 110, stop=90), _trade(None, 100, 120, stop=90)]
    s = compute_metrics(trades)
    assert math.isinf(s.profit_factor)


@pytest.mark.parametrize(
    ("exits", "expected"),
    [([110, 120], None), ([100], 0.0), ([110, 95], 2.0)],
)
def test_profit_factor_in_json(exits, expected):
    summary = compute_metrics([_trade(None, 100, price, stop=90) for price in exits])
    data = json.loads(json.dumps(summary.as_dict(), allow_nan=False))
    assert data["profit_factor"] == expected
    if expected is None:
        assert math.isinf(summary.profit_factor)
        assert "∞" in str(summary)


def test_empty_raises():
    with pytest.raises(ValueError):
        compute_metrics([])


def test_max_drawdown():
    # equity: +10, +20(peak), -5 -> 15, -25 -> -10 ... worst drop from 20 to -10 = -30
    assert max_drawdown([10, 10, -5, -25]) == pytest.approx(-30.0)


def test_max_drawdown_no_drawdown():
    assert max_drawdown([10, 5, 5]) == 0.0


def test_max_losing_streak():
    trades = [
        _trade(None, 100, 110, stop=90),  # win
        _trade(None, 100, 95, stop=90),  # loss
        _trade(None, 100, 95, stop=90),  # loss
        _trade(None, 100, 95, stop=90),  # loss
        _trade(None, 100, 110, stop=90),  # win
        _trade(None, 100, 95, stop=90),  # loss
    ]
    assert max_losing_streak(trades) == 3
