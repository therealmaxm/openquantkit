"""Command-line interface for OpenQuantKit, built with Typer."""

from __future__ import annotations

import json
from pathlib import Path

import typer

from openquantkit import __version__
from openquantkit.backtest import run_backtest
from openquantkit.importer import load_trades_csv
from openquantkit.risk import position_size

app = typer.Typer(
    help="OpenQuantKit — transparent backtesting & trading analytics. "
    "Educational software, not financial advice.",
    add_completion=False,
)


def _version_callback(value: bool) -> None:
    if value:
        typer.echo(f"OpenQuantKit {__version__}")
        raise typer.Exit()


@app.callback()
def main(
    version: bool = typer.Option(
        False,
        "--version",
        callback=_version_callback,
        is_eager=True,
        help="Show the version and exit.",
    ),
) -> None:
    """OpenQuantKit command-line interface."""


@app.command()
def analyze(
    csv_path: Path = typer.Argument(..., help="Path to a trades CSV file."),
    json_output: bool = typer.Option(
        False,
        "--json",
        help="Print the performance summary as JSON.",
    ),
) -> None:
    """Analyze a CSV of trades and print a performance summary."""
    try:
        trades = load_trades_csv(csv_path)
    except (FileNotFoundError, ValueError) as exc:
        typer.secho(f"Error: {exc}", fg=typer.colors.RED, err=True)
        raise typer.Exit(code=1) from exc

    if not trades:
        typer.secho("No trades found in file.", fg=typer.colors.YELLOW)
        raise typer.Exit(code=1)

    result = run_backtest(trades)
    if json_output:
        typer.echo(json.dumps(result.summary.as_dict()))
    else:
        typer.echo(result)


@app.command()
def size(
    account: float = typer.Option(..., "--account", "-a", help="Account balance."),
    risk_pct: float = typer.Option(
        1.0, "--risk", "-r", help="Percent of account to risk (e.g. 1 for 1%)."
    ),
    entry: float = typer.Option(..., "--entry", "-e", help="Planned entry price."),
    stop: float = typer.Option(..., "--stop", "-s", help="Planned stop price."),
) -> None:
    """Calculate position size for a planned trade (fixed-fractional risk)."""
    try:
        units = position_size(account, risk_pct / 100, entry, stop)
    except ValueError as exc:
        typer.secho(f"Error: {exc}", fg=typer.colors.RED, err=True)
        raise typer.Exit(code=1) from exc

    risked = account * (risk_pct / 100)
    typer.echo(
        f"Risking ${risked:,.2f} ({risk_pct:.2f}%) → position size: {units:,.2f} units "
        f"(round down to {int(units)})."
    )


if __name__ == "__main__":
    app()
