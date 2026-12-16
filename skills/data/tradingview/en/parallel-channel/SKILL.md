---
name: tradingview-parallel-channel
title: "Parallel Channel and drawing templates"
description: "Set a baseline and offset, then reuse the same visual settings on matching tools."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Parallel Channel", "Channel levels", "Drawing template"]
sources:
  - title: "TradingView · Parallel channel drawing tool"
    url: "https://www.tradingview.com/support/solutions/43000518117/"
  - title: "TradingView · How to apply a template to several tools of the same type at once?"
    url: "https://www.tradingview.com/support/solutions/43000677801/"
---

# Parallel Channel and drawing templates

**Left toolbar → Trend tools → Channels → Parallel Channel**. Place the first two points to define the baseline’s span and slope.

- Move perpendicular to the baseline and click a third time to define the parallel boundary. The side of the baseline determines the offset direction.

- Drag a baseline end to rotate the channel or a width handle to change separation. Drag the channel body to preserve both dimensions.

![Baseline — Points 1 + 2 · Width — Point 3 · Drawing template — Reuse style](./assets/controls.svg)

- Double-click → **Style**. Set a level to `0.5` for a middle line, adjust strokes and fill opacity, then extend left or right independently.

- Open the floating toolbar’s **Drawing template → Save as…** and name the settings. Choose that name on another parallel channel.

- Use `⌘` + click (`Ctrl` + click) to select several channels and apply one template from the context menu. Their individual anchors remain in place.
