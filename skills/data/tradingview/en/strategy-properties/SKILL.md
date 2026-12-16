---
name: tradingview-strategy-properties
title: "Strategy properties and simulated fills"
description: "Set initial capital, order size, costs and historical fill resolution."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Initial capital", "Order size", "Commission", "Slippage", "Bar Magnifier"]
sources:
  - title: "TradingView · Strategy properties"
    url: "https://www.tradingview.com/support/solutions/43000628599/"
  - title: "TradingView · What is bar magnifier backtesting mode"
    url: "https://www.tradingview.com/support/solutions/43000669285/"
  - title: "TradingView · Strategy produces unrealistic results on non-standard chart types (Heikin Ashi, Renko, etc.)"
    url: "https://www.tradingview.com/support/solutions/43000481029/"
---

# Strategy properties and simulated fills

**Strategy legend → Settings → Properties**. These parameters control the historical emulator independently of Paper Trading account settings.

- **Initial capital** sets the starting balance. **Base currency** determines the unit for monetary results. Default follows the symbol currency.

- **Order size** can use fixed units, cash or a percentage of equity. The instrument’s minimum quantity and explicit script sizing can constrain the result.

![Initial capital — Base currency · Commission — Per order · % · Slippage — Ticks × tick size](./assets/controls.svg)

- **Commission** accepts a percentage, cash per contract or cash per order. Entry and exit can each incur commission.

- **Slippage** is in ticks for market and stop fills. Two ticks at a tick size of 0.25 shift the simulated price by 0.50.

- **Bar Magnifier** uses available lower-interval prices for intrabar fills. Standard candles keep the emulator tied to original prices instead of synthetic chart values.
