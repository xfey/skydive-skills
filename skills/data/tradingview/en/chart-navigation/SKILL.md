---
name: tradingview-chart-navigation
title: "Go to date, focused zoom and reset"
description: "Navigate to a timestamp or custom window and recover the latest bars."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Go to date", "Custom range", "Reset chart view"]
sources:
  - title: "TradingView · How to go to the specific date on the chart"
    url: "https://www.tradingview.com/support/solutions/43000482911/"
  - title: "TradingView · How can I keep chart position in time after applying a new interval?"
    url: "https://www.tradingview.com/support/solutions/43000740649/"
  - title: "TradingView · Keyboard shortcuts"
    url: "https://www.tradingview.com/support/shortcuts/"
---

# Go to date, focused zoom and reset

**Bottom toolbar → Go to → Date** `⌥G` (`Alt+G`). Select a date and, on intraday charts, enter the time in the chart’s displayed time zone.

- Use **Custom range** for two endpoints. The symbol’s history and the interval’s bar limit determine how far the chart can load.

- Drag the canvas horizontally to pan. With the chart focused, `←` and `→` move one bar at a time.

![Go to date — ⌥G / Alt+G · Custom range — Start → end · Reset chart view — ⌥R / Alt+R](./assets/controls.svg)

- Point at the target and use `⌘` + wheel (`Ctrl` + wheel) for focused zoom. Drag the bottom axis to adjust bar spacing.

- Under **Settings → Scales and lines → Time scale**, enable **Save chart left edge position when changing interval** to retain the starting date.

- Use **Reset chart view** `⌥R` (`Alt+R`) to recover the default framing. Double-click just the price axis for a vertical refit.
