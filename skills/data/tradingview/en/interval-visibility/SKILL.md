---
name: tradingview-interval-visibility
title: "Drawing and indicator visibility by timeframe"
description: "Show objects only on selected interval families or numeric ranges."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Intervals visibility", "Visibility", "Timeframes", "Object Tree"]
sources:
  - title: "TradingView · How to set drawing visibility on different intervals"
    url: "https://www.tradingview.com/support/solutions/43000484410/"
  - title: "TradingView · How to quickly adjust visibility of a drawing or indicator"
    url: "https://www.tradingview.com/support/solutions/43000686263/"
---

# Drawing and indicator visibility by timeframe

**Double-click a drawing → Settings → Visibility**. For an indicator, use the legend gear → **Visibility**.

- Enable the interval families to include, such as minutes, hours or days. Clear a family to hide the object throughout that group.

- Where range fields appear, set both ends. A Minutes range of 15–60 excludes 5-minute charts while retaining 15 and 30 minutes.

![5 min — Below minimum · 15–60 min — Visible · 1 day — Disabled](./assets/controls.svg)

- Right-click the object → **Intervals visibility** for presets based on the current interval. The floating **…** menu offers the same shortcut.

- Reopen Visibility to refine the preset. This filters display by chart interval independently of an indicator’s calculation timeframe.

- If an object stays hidden, check its eye and parent folder in **Object Tree**, then the global hide control and the chart’s symbol.
