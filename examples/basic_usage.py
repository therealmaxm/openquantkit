"""Minimal end-to-end example of using OpenQuantKit as a library.

Run from the project root:

    python examples/basic_usage.py
"""

from pathlib import Path

from openquantkit import compute_metrics, load_trades_csv, position_size, run_backtest

HERE = Path(__file__).parent


def main() -> None:
    # 1. Load trades from CSV
    trades = load_trades_csv(HERE / "sample_trades.csv")
    print(f"Loaded {len(trades)} trades.\n")

    # 2. Inspect a single trade
    first = trades[0]
    print(f"First trade: {first.symbol} {first.direction}")
    print(f"  P&L: ${first.pnl:,.2f}")
    print(f"  R-multiple: {first.r_multiple:.2f}R\n")

    # 3. Compute performance metrics
    summary = compute_metrics(trades)
    print(summary)

    # 4. Full backtest result (summary + equity curve)
    result = run_backtest(trades)
    print(f"\nFinal equity (cumulative P&L): ${result.equity_curve[-1]:,.2f}")

    # 5. Plan a future trade: how big a position should I take?
    units = position_size(account_balance=25_000, risk_pct=0.01, entry_price=5100, stop_price=5085)
    print(f"\nPlanning: risk 1% of $25,000 with a 15-point stop → {units:.1f} units.")


if __name__ == "__main__":
    main()
