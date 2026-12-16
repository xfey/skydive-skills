---
name: tradingview-deep-backtesting
title: "Deep Backtesting date range and updates"
description: "Run a report beyond loaded chart history and return to the chart session."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Chart session", "Deep Backtesting", "Update report"]
sources:
  - title: "TradingView · How Deep Backtesting works"
    url: "https://www.tradingview.com/support/solutions/43000666265/"
  - title: "TradingView · Why do the data of the regular mode and Deep Backtesting not match?"
    url: "https://www.tradingview.com/support/solutions/43000666266/"
  - title: "TradingView · What restrictions apply while using the Deep Backtesting mode on continuous futures?"
    url: "https://www.tradingview.com/support/solutions/43000730038/"
---

# Deep Backtesting date range and updates

**Strategy Report → Date range**. Add a strategy via **Indicators → Technicals → Strategies**, then select the test’s start and end dates.

- On Premium and higher plans a custom historical range starts Deep Backtesting automatically. Look for the pink indicator in the report.

- The range draws on available symbol history, up to two million bars and one million trades. Intraday continuous futures can have a shorter history.

![Chart session — Loaded bars · Deep Backtesting — Custom history · Update report — Report only](./assets/controls.svg)

- Changing the start date can change initial values for cumulative or smoothed calculations. Compare results with identical symbol, interval, dates and properties.

- After changing the strategy or settings, click **Update report**. Deep results appear in the report only. Chart markers still correspond to the chart session.

- Choose **Reset to chart session** to return to loaded bars. Tick-based intervals do not support Deep Backtesting.
