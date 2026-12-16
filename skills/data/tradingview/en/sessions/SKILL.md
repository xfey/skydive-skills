---
name: tradingview-sessions
title: "Session hours, breaks and time zones"
description: "Control which intraday bars load and how the time axis labels them."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["RTH", "ETH", "Timezone", "Session breaks"]
sources:
  - title: "TradingView · I want to access Extended Hours data"
    url: "https://www.tradingview.com/support/solutions/43000502023/"
  - title: "TradingView · Regular and Electronic trading hours for CME futures"
    url: "https://www.tradingview.com/support/solutions/43000670909/"
  - title: "TradingView · I cannot remove blue vertical lines on my chart"
    url: "https://www.tradingview.com/support/solutions/43000762935/"
---

# Session hours, breaks and time zones

**Intraday chart → bottom right → RTH / ETH** or **Settings → Symbol → Session**. Switch with `⌥⇧E` (`Alt+Shift+E`).

- For stocks, Regular Trading Hours shows the core session. Extended Trading Hours adds available pre-market and post-market bars.

- Set extended-hours shading under **Symbol**. Without extended feed data the corner switch can be absent.

![RTH — Regular hours · ETH — Full session · Session breaks — Day boundaries](./assets/controls.svg)

- On supported CME futures ETH means Electronic Trading Hours. The shortened RTH view affects intraday bars and leaves the daily bar intact.

- Click the bottom clock to select a city or **Exchange**. Exchange follows the symbol’s venue. Changing the clock relabels timestamps.

- Right-click the time axis → **Session breaks** or use **Settings → Events** for vertical dividers. They leave session inclusion unchanged.
