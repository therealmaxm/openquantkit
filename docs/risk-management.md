# Risk Management

Position sizing is the part of trading you can actually control. OpenQuantKit
includes simple, transparent helpers for it.

> ⚠️ Educational software, not financial advice. These tools help you apply
> **your own** risk rules consistently — they do not tell you what risk to take.

## The fixed-fractional model

The most common retail approach: risk a fixed *percentage* of your account on
each trade (commonly 0.5%–2%). Two steps:

1. **Dollars at risk** = `account_balance × risk_pct`
2. **Position size** = `dollars_at_risk ÷ |entry_price − stop_price|`

Because risk is a percentage of equity, your bet size shrinks during drawdowns
and grows as the account recovers — automatic protection against ruin.

## Using the CLI

```bash
openquantkit size --account 25000 --risk 1 --entry 5100 --stop 5085
```

```
Risking $250.00 (1.00%) → position size: 16.67 units (round down to 16).
```

Always **round down** so you never exceed your intended risk.

## Using Python

```python
from openquantkit import position_size, risk_amount

# How many dollars am I risking?
risk_amount(account_balance=25_000, risk_pct=0.01)   # 250.0

# How many units should I trade?
position_size(
    account_balance=25_000,
    risk_pct=0.01,        # 1%
    entry_price=5100,
    stop_price=5085,      # 15-point stop
)                          # 16.67  -> trade 16
```

## Principles worth remembering

- **Define your stop before you enter.** No stop means no defined risk and no
  R-multiple.
- **Keep per-trade risk small and consistent.** Consistency is what makes your
  expectancy meaningful.
- **Think in R, not dollars.** A `−1R` loss is just a normal cost of doing
  business. Strings of them are expected — see *max losing streak* in
  [metrics-explained.md](metrics-explained.md).
- **Survive first.** Position sizing exists to keep you in the game long enough
  for a positive expectancy to play out.

## What this is *not*

OpenQuantKit does not model margin requirements, contract multipliers, slippage,
or correlation between open positions. For futures, remember that a "unit" is one
contract and that contract value ≠ price — account for the multiplier yourself
until native futures support lands (see [roadmap.md](roadmap.md)).
