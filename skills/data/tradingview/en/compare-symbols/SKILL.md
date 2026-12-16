---
name: tradingview-compare-symbols
title: "Comparison overlays and separate panes"
description: "Choose a shared percentage base, independent prices or a second plot area."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Compare symbols", "Overlay", "Same % scale", "New pane"]
sources:
  - title: "TradingView · Compare: see how symbols perform side by side"
    url: "https://www.tradingview.com/support/solutions/43000543053/"
  - title: "TradingView · The link to the price scale setting is gone from the Indicators/Symbol settings window"
    url: "https://www.tradingview.com/support/solutions/43000480202/"
---

# Comparison overlays and separate panes

**Top toolbar → Compare symbols (+)**. Search for the second ticker and hover its result to expose placement choices.

- **Same % scale** overlays both series and sets their starting values to 0% at the left of the visible window.

- Pan or zoom to change that reference. A missing session can leave one line without a sample at the other’s first timestamp.

![Same % scale — 0% · first visible · New price scale — Left + right · New pane — Shared time](./assets/controls.svg)

- **New price scale** keeps the overlay with separate units. Read each label on the scale assigned to that series.

- **New pane** puts the added series below the first with aligned times. Drag the divider to change its height.

- Use the added series’ legend gear to change line style or its **… → Pin to scale** to reassign the axis. Remove it with the legend’s ×.
