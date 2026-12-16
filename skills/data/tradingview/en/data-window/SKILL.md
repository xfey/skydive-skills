---
name: tradingview-data-window
title: "Data Window and chart table view"
description: "Inspect one bar’s OHLC and indicator values or compare adjacent rows."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Crosshair", "Data Window", "Table view"]
sources:
  - title: "TradingView · Getting started with Supercharts"
    url: "https://www.tradingview.com/support/solutions/43000746464/"
  - title: "TradingView · How to view chart data as a table"
    url: "https://www.tradingview.com/support/solutions/43000765410/"
  - title: "TradingView · Keyboard shortcuts"
    url: "https://www.tradingview.com/support/shortcuts/"
---

# Data Window and chart table view

**Right toolbar → Object Tree and Data Window → Data Window** `⌥D` (`Alt+D`). Move the crosshair over a bar in the active chart.

- Read the timestamp and open, high, low and close together. Moving vertically at one timestamp changes the pointer price independently of that bar’s close.

- Expand indicator entries for the same timestamp. A multi-plot study can show separate values for each enabled output.

![Crosshair — Selected bar · Data Window — ⌥D / Alt+D · Table view — Newest first](./assets/controls.svg)

- An empty value can indicate insufficient history for the input length or a higher timeframe awaiting confirmation. Treat it separately from zero.

- Right-click the chart background → **Table view** for one timestamp per row and columns for the visible series and indicators.

- The newest row is at the top and updates automatically. Hidden indicators are omitted. Change the symbol from the watchlist to refresh the table.
