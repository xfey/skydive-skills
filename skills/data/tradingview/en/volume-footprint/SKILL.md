---
name: tradingview-volume-footprint
title: "Volume Footprint cells and imbalances"
description: "Read volume at each price inside a bar and adjust aggregation and highlighting."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Buy and sell", "Delta", "Imbalance"]
sources:
  - title: "TradingView · Volume footprint charts: a complete guide"
    url: "https://www.tradingview.com/support/solutions/43000726164/"
  - title: "TradingView · Advanced intraday chart types"
    url: "https://www.tradingview.com/support/solutions/43000758617/"
---

# Volume Footprint cells and imbalances

**Chart type → Volume footprint → Settings → Symbol**. Zoom in horizontally until individual price cells fit inside each bar.

- Adjust row sizing or **Ticks per row**. Larger groups combine neighboring price levels and change the row totals.

- **Buy and sell** places sell volume on the left and buy volume on the right. **Delta** subtracts sell from buy. **Total** adds both.

![Buy and sell — Sell · buy · Delta — Buy − sell · Imbalance — Diagonal test](./assets/controls.svg)

- Choose **Cluster** for equal-width cells or **Profile** for volume bars. Display **POC** to mark the highest-volume row within each candle.

- **Imbalance** compares buy volume to sells one row below or sells to buys one row above. Set the percentage threshold and consecutive rows for stacked highlights.

- Classification depends on the available tick or intrabar data. Historical detail can change with data granularity, even at the same chart interval.
