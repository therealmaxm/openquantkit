import pytest

from openquantkit.importer import export_trades_csv, load_trades_csv
from openquantkit.models import Trade

CSV_CONTENT = """symbol,direction,entry_price,stop_price,exit_price,size,entry_date,exit_date,fees
ES,long,5000,4990,5030,1,2026-01-02,2026-01-02,2.5
NQ,short,17500,17560,17400,1,2026-01-03,2026-01-03,2.5
AAPL,long,190.0,,196.5,10,2026-01-05,2026-01-08,0
"""


def test_load_trades_csv(tmp_path):
    path = tmp_path / "trades.csv"
    path.write_text(CSV_CONTENT)

    trades = load_trades_csv(path)
    assert len(trades) == 3

    es = trades[0]
    assert es.symbol == "ES"
    assert es.direction == "long"
    assert es.entry_price == 5000
    assert es.stop_price == 4990
    assert es.pnl == pytest.approx(30 - 2.5)

    # Missing stop_price becomes None and disables R-multiple
    aapl = trades[2]
    assert aapl.stop_price is None
    assert aapl.r_multiple is None


def test_missing_file_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_trades_csv(tmp_path / "nope.csv")


def test_missing_required_column_raises(tmp_path):
    path = tmp_path / "bad.csv"
    path.write_text("symbol,direction,entry_price\nES,long,5000\n")
    with pytest.raises(ValueError):
        load_trades_csv(path)


def test_negative_entry_price_raises(tmp_path):
    path = tmp_path / "bad.csv"
    path.write_text("symbol,direction,entry_price,exit_price\nES,long,-100,5030\n")
    with pytest.raises(ValueError, match="entry_price"):
        load_trades_csv(path)


def test_zero_entry_price_raises(tmp_path):
    path = tmp_path / "bad.csv"
    path.write_text("symbol,direction,entry_price,exit_price\nES,long,0,5030\n")
    with pytest.raises(ValueError, match="entry_price"):
        load_trades_csv(path)


def test_negative_exit_price_raises(tmp_path):
    path = tmp_path / "bad.csv"
    path.write_text("symbol,direction,entry_price,exit_price\nES,long,5000,-50\n")
    with pytest.raises(ValueError, match="exit_price"):
        load_trades_csv(path)


def test_zero_exit_price_raises(tmp_path):
    path = tmp_path / "bad.csv"
    path.write_text("symbol,direction,entry_price,exit_price\nES,long,5000,0\n")
    with pytest.raises(ValueError, match="exit_price"):
        load_trades_csv(path)


def test_export_roundtrip(tmp_path):
    trades = [
        Trade(symbol="ES", direction="long", entry_price=5000, stop_price=4990, exit_price=5030),
    ]
    out = tmp_path / "out.csv"
    export_trades_csv(trades, out)

    reloaded = load_trades_csv(out)
    assert reloaded[0].symbol == "ES"
    assert reloaded[0].pnl == pytest.approx(30.0)
