import json

from typer.testing import CliRunner

from openquantkit.cli import app

CSV_CONTENT = """symbol,direction,entry_price,stop_price,exit_price,size,entry_date,exit_date,fees
ES,long,5000,4990,5030,1,2026-01-02,2026-01-02,2.5
NQ,short,17500,17560,17530,1,2026-01-03,2026-01-03,2.5
"""


def test_analyze_json_outputs_summary_dict(tmp_path):
    path = tmp_path / "trades.csv"
    path.write_text(CSV_CONTENT)

    result = CliRunner().invoke(app, ["analyze", str(path), "--json"])

    assert result.exit_code == 0
    payload = json.loads(result.stdout)
    assert payload["total_trades"] == 2
    assert payload["wins"] == 1
    assert payload["losses"] == 1
    assert payload["net_pnl"] == -5.0
    assert "Performance Summary" not in result.stdout
