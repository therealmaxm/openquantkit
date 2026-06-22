# Metrics Explained

OpenQuantKit's whole philosophy is transparency: you should be able to read
exactly how every number is produced. This page documents each metric and its
formula. The implementation lives in
[`src/openquantkit/metrics.py`](../src/openquantkit/metrics.py).

> ⚠️ Educational software, not financial advice.

## Per-trade values

These come from the [`Trade`](../src/openquantkit/models.py) model.

### P&L (profit & loss)

```
pnl = (exit_price − entry_price) × size × direction − fees
```

`direction` is `+1` for long, `−1` for short.

### Initial risk

The dollar amount you stood to lose if your stop was hit:

```
initial_risk = |entry_price − stop_price| × size
```

Only defined when a `stop_price` is provided.

### R-multiple

Your result normalized by what you risked. The single most useful number in
trade analysis, because it makes trades comparable regardless of size:

```
R = pnl ÷ initial_risk
```

A `+2R` trade made twice what you risked; a `−1R` trade was a full stop-out.

#### Worked example

Suppose you buy a stock at **$100** with a stop loss at **$95** and purchase
**1 share**.

```
entry_price = $100
stop_price  = $95
size        = 1 share
```

Your initial risk is:

```
initial_risk = |100 − 95| × 1
initial_risk = $5
```

If the stock later reaches **$110** and you exit the trade:

```
pnl = (110 − 100) × 1
pnl = $10
```

Your R-multiple is:

```
R = pnl ÷ initial_risk
R = 10 ÷ 5
R = 2
```

This trade earned **+2R**, meaning you made twice the amount you originally
risked.

Other possible outcomes:

* Exit at **$105** → **+1R**
* Exit at **$100** → **0R**
* Exit at **$95** → **−1R**
* Exit at **$90** → **−2R**

Thinking in R rather than dollars makes trades comparable across different
account sizes and position sizes.

## Aggregate metrics

### Total trades

Count of all closed trades.

### Wins / Losses

* **Win**: `pnl > 0`
* **Loss**: `pnl < 0`
* (A trade with exactly `pnl == 0` counts as neither.)

### Win rate

```
win_rate = wins ÷ total_trades
```

**Note:** a high win rate is not the same as profitability. A strategy can win
90% of the time and still lose money if the losers are large.

### Average win / Average loss

```
average_win  = (sum of all winning P&L) ÷ wins
average_loss = (sum of all losing P&L)  ÷ losses     # negative number
```

### Profit factor

Gross profit relative to gross loss:

```
profit_factor = (sum of winning P&L) ÷ |sum of losing P&L|
```

* `> 1.0` → profitable
* `= 1.0` → break-even
* Displayed as `∞` when there are no losing trades.

### Expectancy (in R)

The average R-multiple per trade — what you can expect to make (in units of
risk) on a typical trade:

```
expectancy_R = mean(R over trades that have a stop)
```

A positive expectancy is the foundation of a viable strategy.

### Net R

Total R earned across all trades with a defined stop:

```
net_R = sum(R)
```

### Net P&L

Simple sum of every trade's P&L (in account currency).

### Max drawdown

The largest peak-to-trough decline of the cumulative equity curve, reported as a
negative number. Built by walking the trades in order, tracking the running
equity high-water mark, and recording the worst drop below it:

```
equity = running sum of pnl
drawdown at each point = equity − running_peak
max_drawdown = the most negative drawdown observed
```

This measures the worst losing run you would have lived through.

### Max losing streak

The longest run of consecutive losing trades. A psychological reality check: can
you stick to the plan through this many losses in a row?

## Why R-multiples matter

Two traders can both be "up 5%," but if one did it with `+10R` of disciplined
small risk and the other with one oversized lucky trade, they are not running the
same strategy. R-multiples expose that difference. This is why OpenQuantKit puts
expectancy and net R front and center.
