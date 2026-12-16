---
name: tradingview-pine-screener
title: "Pine Screener sources, plots and rescans"
description: "Scan a watchlist or index with a compatible indicator through the GUI."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Pine Screener", "Watchlist", "Indicator", "Scan"]
sources:
  - title: "TradingView · TradingView Pine Screener: key features and requirements"
    url: "https://www.tradingview.com/support/solutions/43000742436/"
  - title: "TradingView · How to scan watchlist or flagged list?"
    url: "https://www.tradingview.com/support/solutions/43000724549/"
---

# Pine Screener sources, plots and rescans

**Products → Screeners → Pine** or **right toolbar → Pine Screener**. Open the source selector above the results table.

- Choose **Watchlists** for a custom or colored list, or **Indices** for index members. A mixed watchlist can include several asset types.

- Open the indicator selector and choose a compatible built-in, personal or community indicator. Configure its inputs and scan timeframe.

![Source — List or index · Indicator — Plot filters · Scan — Last 500 bars](./assets/controls.svg)

- Pick an available plot, set a comparison condition and run **Scan**. Click a plot’s column to sort matching symbols by its value.

- The calculation uses the last 500 standard bars and regular hours. A longer chart history, extended session or synthetic candles can produce other values.

- Results reflect the time of the scan. Rerun after changing the source, inputs or filters, or to obtain newer values.
