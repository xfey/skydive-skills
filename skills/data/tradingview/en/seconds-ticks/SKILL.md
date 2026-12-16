---
name: tradingview-seconds-ticks
title: "Seconds and tick-based bars"
description: "Separate elapsed time, transaction count and minimum price movement."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Seconds", "Tick charts", "Range bars"]
sources:
  - title: "TradingView · What are second-based intervals"
    url: "https://www.tradingview.com/support/solutions/43000762068/"
  - title: "TradingView · What are tick-based intervals"
    url: "https://www.tradingview.com/support/solutions/43000709225/"
---

# Seconds and tick-based bars

**Chart interval → Seconds / Ticks**. Availability depends on the subscription and data feed. Select a supported symbol before opening the list.

- Seconds use clock windows. The standard choices are 1, 5, 10, 15, 30 and 45 seconds. On Ultimate, enter `20S` or use **Add custom interval** for 1–299 seconds.

- Ticks use successive transactions. `10T` closes after ten ticks regardless of the elapsed seconds or size of each trade.

![Seconds — 5 s / bar · Ticks — 10T / bar · Range — 10R = 10 × tick size](./assets/controls.svg)

- Choose 1, 10, 100 or 1000 ticks. Custom tick counts are unavailable. `10R` uses minimum price increments instead.

- Compare timestamps with the crosshair. Uniform horizontal bar spacing on a tick chart can represent very different durations.

- Tick intervals exclude server alerts, Bar Replay and Deep Backtesting. Switch to a supported time interval to use those controls.
