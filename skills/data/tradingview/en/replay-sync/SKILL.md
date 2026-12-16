---
name: tradingview-replay-sync
title: "All-chart replay and historical simulation"
description: "Coordinate mixed intervals and distinguish Replay Trading from current-feed controls."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["All charts", "Auto interval", "Replay Trading"]
sources:
  - title: "TradingView · How do I turn Bar Replay on?"
    url: "https://www.tradingview.com/support/solutions/43000474024/"
  - title: "TradingView · How to select replay interval for the Bar Replay"
    url: "https://www.tradingview.com/support/solutions/43000739158/"
  - title: "TradingView · Learn to trade on historical data"
    url: "https://www.tradingview.com/support/solutions/43000691889/"
---

# All-chart replay and historical simulation

**Multi-chart layout → Bar Replay → All charts**. Select the starting bar on one chart. The cut line follows the same time across the grid.

- Select single-chart mode to replay only the active cell. Standard candles support replay. Spread, tick and nonstandard charts have replay restrictions.

- **Auto select interval** chooses a common compatible step. For 2-minute and 17-minute charts the shared update interval is one minute.

![All charts — Shared cut point · Auto interval — 2m + 17m → 1m · Replay Trading — Session only](./assets/controls.svg)

- Existing server alerts, watchlist quotes and Paper Trading orders still follow current feeds. New server alerts and FRVP are unavailable during replay.

- Open **Replay Trading** for historical fills. Before Play, set initial capital, currency and commission in that panel. Orders there follow replayed data.

- Export **Performance** or **List of trades** from the replay report before closing the session. These records do not enter Paper Trading history.
