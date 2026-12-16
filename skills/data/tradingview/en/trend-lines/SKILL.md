---
name: tradingview-trend-lines
title: "Trend lines, rays and constrained clones"
description: "Control endpoint extension, angle snapping and parallel copies."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Trend Line", "Ray", "Extended Line"]
sources:
  - title: "TradingView · Trendline drawing tool"
    url: "https://www.tradingview.com/support/solutions/43000518095/"
  - title: "TradingView · Ray drawing tool"
    url: "https://www.tradingview.com/support/solutions/43000518113/"
  - title: "TradingView · Keyboard shortcuts"
    url: "https://www.tradingview.com/support/shortcuts/"
---

# Trend lines, rays and constrained clones

**Left toolbar → Trend tools → Lines → Trendline** `⌥T` (`Alt+T`). Click the start and end points. Drag an endpoint to pivot around the other.

- Hold `Shift` when placing the second point for a horizontal or 45° constraint. A change in axis proportions can alter the displayed angle.

- **Ray** starts at the first point and passes through the second. **Extended Line** projects beyond both points.

![Trend Line — Two endpoints · Ray — One direction · Extended Line — Both directions](./assets/controls.svg)

- Use `⌥H` (`Alt+H`) for a horizontal line, `⌥J` (`Alt+J`) for a horizontal ray or `⌥V` (`Alt+V`) for a vertical line.

- Drag the body to translate both anchors. `⌘` + drag (`Ctrl` + drag) on the body creates a parallel copy. Hold `Shift` during a move to constrain its axis.

- Double-click → **Coordinates** for endpoint prices and bar positions. Under **Style → Stats**, display bar count, price range or angle.
