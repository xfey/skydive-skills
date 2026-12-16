---
name: tradingview-scale-modes
title: "Auto, logarithmic, percentage and inverted scales"
description: "Choose how prices map to vertical distance and where relative scales start."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Logarithmic", "Percentage", "Indexed to 100", "Invert scale", "Auto"]
sources:
  - title: "TradingView · How to configure your Supercharts"
    url: "https://www.tradingview.com/support/solutions/43000748166/"
  - title: "TradingView · How to enable Autoscale"
    url: "https://www.tradingview.com/support/solutions/43000762826/"
  - title: "TradingView · Keyboard shortcuts"
    url: "https://www.tradingview.com/support/shortcuts/"
---

# Auto, logarithmic, percentage and inverted scales

**Right-click the price scale** or open its gear menu. **Auto** fits the visible range. Drag the axis to scale manually and double-click to reset it.

- **Regular** gives equal height to equal price differences. **Logarithmic** `⌥L` (`Alt+L`) gives equal height to equal ratios, such as 10→20 and 20→40.

- **Percent** (Percentage) `⌥P` (`Alt+P`) shows `(price/base − 1) × 100%`. The first visible value supplies the base, so panning can change every label.

![Regular — 10 · 20 · 30 · Logarithmic — 10 · 20 · 40 · Indexed to 100 — 100 → 125](./assets/controls.svg)

- **Indexed to 100** shows `100 × price/base`. A change from 80 to 100 reads 125 on this axis and +25% on Percentage.

- **Invert scale** `⌥I` (`Alt+I`) places larger values lower. The underlying prices and formulas remain unchanged.

- Choose **Scale price chart only** if an overlay stretches the auto range. Turn it off to include the other scaled plots again.
