---
name: tradingview-spread-formulas
title: "Spread charts and formula symbols"
description: "Combine symbols arithmetically and account for intraday reconstruction."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Spread charts", "Ratio", "Reciprocal", "Formula symbols"]
sources:
  - title: "TradingView · Spread charts explained"
    url: "https://www.tradingview.com/support/solutions/43000502298/"
  - title: "TradingView · Why do Spread Charts have different Daily and Intraday calculations?"
    url: "https://www.tradingview.com/support/solutions/43000690935/"
---

# Spread charts and formula symbols

**Symbol Search → formula field**. Click the ticker first to enter an expression starting with a number, such as `1/EURUSD`.

- Enter `AAPL/SPY` and press `Enter` to plot one ratio. Qualify each leg where necessary, for example `NASDAQ:AAPL/AMEX:SPY`.

- Use `+`, `-`, `*` and `/` with constants or up to ten distinct symbols. `AAPL-2*SPY` doubles the second term before subtraction.

![Ratio — AAPL / SPY · Reciprocal — 1 / EURUSD · Weighted spread — A − 2 × B](./assets/controls.svg)

- A reciprocal changes the values themselves. **Invert scale** only changes the vertical reading direction.

- Check each feed’s currency, session and missing bars. A ratio combines the quoted units directly without automatically aligning currencies.

- Live ticks can set extremes that historical one-minute reconstruction misses. Reloading can change intraday highs and lows. Daily spreads combine each leg’s daily values, so their extremes can differ from intraday aggregates.
