---
name: tradingview-range-measure
title: "Measure and persistent date and price ranges"
description: "Read ticks, percentages, elapsed time and bars between two points."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Measure", "Price Range", "Date Range", "Date and Price Range"]
sources:
  - title: "TradingView · Date and price range drawing tools"
    url: "https://www.tradingview.com/support/solutions/43000516996/"
  - title: "TradingView · Keyboard shortcuts"
    url: "https://www.tradingview.com/support/shortcuts/"
---

# Measure and persistent date and price ranges

**Left toolbar → Measure** or hold `Shift` and click the first point, then move to the second point for a temporary ruler.

- The vertical readout gives signed price change, change relative to the start and tick count. Reversing the points changes the percentage denominator.

- The horizontal readout gives bars and elapsed time. Session gaps count toward elapsed time without adding chart bars.

![Price Range — Δ price · % · Date Range — Bars · time · Date and Price — Two dimensions](./assets/controls.svg)

- For a saved annotation open **Forecasting and measurement tools → Price Range** and place two price levels. Select **Date Range** for a time span.

- **Date and Price Range** takes diagonal corners. Drag a corner to revise the interval and price difference together.

- Double-click the range → **Style** to choose text and fill. Enable volume on supported date ranges to sum the included bars.
