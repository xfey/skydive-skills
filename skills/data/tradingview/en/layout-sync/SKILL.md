---
name: tradingview-layout-sync
title: "Sync in Layout and chart groups"
description: "Link symbols, intervals, cursors or visible dates independently."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Sync in layout", "Symbol", "Interval", "Crosshair", "Date range"]
sources:
  - title: "TradingView · How to sync the charts of my layout?"
    url: "https://www.tradingview.com/support/solutions/43000629992/"
  - title: "TradingView · How to synchronize the Date Range on multichart"
    url: "https://www.tradingview.com/support/solutions/43000670346/"
  - title: "TradingView · How to sync selected charts"
    url: "https://www.tradingview.com/support/solutions/43000761094/"
---

# Sync in Layout and chart groups

**Layout setup → Sync in layout**. Open a grid first, then enable only the fields to share across charts.

- **Symbol** propagates a ticker change. Leave **Interval** off to retain different bar durations when switching symbols.

- **Interval** propagates timeframe changes. With Symbol off, different instruments can use the same bar duration.

![Symbol · Interval — Group by emoji · Crosshair — Shared pointer · Date range — Shared window](./assets/controls.svg)

- For selective linking, enable Symbol or Interval, then choose **Symbol/interval chart syncing** in each status line and assign matching emoji. Uncheck an emoji to leave its group.

- **Crosshair** echoes pointer position. **Time** synchronizes navigation to a time point across charts whose intervals can differ.

- **Date range** shares the visible start and end as you scroll or zoom. Different sessions and intervals can still yield different bar counts.
