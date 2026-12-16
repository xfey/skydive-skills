---
name: tradingview-bar-replay
title: "Bar Replay start point, speed and stepping"
description: "Cut a chart at a historical bar and control playback at two independent rates."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Bar Replay", "Play", "Step forward", "Replay interval"]
sources:
  - title: "TradingView · How do I turn Bar Replay on?"
    url: "https://www.tradingview.com/support/solutions/43000474024/"
  - title: "TradingView · How to select replay interval for the Bar Replay"
    url: "https://www.tradingview.com/support/solutions/43000739158/"
  - title: "TradingView · Keyboard shortcuts"
    url: "https://www.tradingview.com/support/shortcuts/"
---

# Bar Replay start point, speed and stepping

**Top toolbar → Bar Replay**. Move the blue scissors line to the intended starting time and click. Later bars disappear from the replay chart.

- Click **Play / Pause** or press `Shift+↓`. Change the speed selector before or during playback to control updates per unit of wall time.

- With playback paused press **Forward** `Shift+→` to advance one replay update. A step can be shorter than a chart bar.

![Cut point — Select a bar · Play / pause — Shift + ↓ · Step forward — Shift + →](./assets/controls.svg)

- Open **Replay interval** beside speed. With 5-minute updates on a 15-minute chart, three full steps cover one full chart bar.

- Choose **Go to…** to place a different cut point. Available history depends on the data source, timeframe and subscription.

- Click **Jump to real-time chart** to return to the present, then × to close the toolbar. Drawings and indicators added during replay can remain.
