---
name: tradingview-indicator-timeframe
title: "Multi-timeframe indicator calculations"
description: "Map higher-timeframe values onto chart bars and control when updates appear."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["MTF", "Wait for close", "Developing bar"]
sources:
  - title: "TradingView · Leveraging multi-timeframe analysis"
    url: "https://www.tradingview.com/support/solutions/43000591555/"
  - title: "TradingView · Custom chart intervals — personalizing your analysis"
    url: "https://www.tradingview.com/support/solutions/43000543883/"
---

# Multi-timeframe indicator calculations

**Indicator gear → Inputs → Calculation → Timeframe**. This MTF dropdown appears on indicators that expose an independent resolution.

- **Chart** follows the active interval. Choose **1 hour** on a 15-minute chart to compute using hourly samples while retaining four chart bars per full hour.

- A length of 20 now refers to 20 hourly samples. Changing the chart interval alone leaves an explicit hourly choice in place.

![MTF — 4 × 15 min → 1 h · Wait for close — Confirmed value · Developing bar — Value can change](./assets/controls.svg)

- Enable **Wait for timeframe closes** to publish a new confirmed value only at the end of each higher-timeframe bar.

- Disable waiting to display developing values as the larger bar forms. These can change before close and look different after a reload.

- Choosing a lower timeframe displays only the last intrabar value per chart bar. Add custom intervals through the chart’s interval menu to extend the shared list.
