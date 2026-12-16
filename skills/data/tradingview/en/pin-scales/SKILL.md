---
name: tradingview-pin-scales
title: "Pin, merge and lock price scales"
description: "Assign series to axes and preserve the price-to-bar ratio during zoom."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Pin to scale", "Merge scales", "Lock price to bar ratio"]
sources:
  - title: "TradingView · The link to the price scale setting is gone from the Indicators/Symbol settings window"
    url: "https://www.tradingview.com/support/solutions/43000480202/"
  - title: "TradingView · How to merge all scales into one"
    url: "https://www.tradingview.com/support/solutions/43000762827/"
  - title: "TradingView · How to configure your Supercharts"
    url: "https://www.tradingview.com/support/solutions/43000748166/"
---

# Pin, merge and lock price scales

**Series legend → … → Pin to scale**. Select an existing scale by letter or create a **New left scale** or **New right scale**.

- Series pinned to the same scale share units and vertical zoom. Drag that axis to move their displayed ranges together.

- For independent units, put the second series on a new price scale. Match each last-value label to its own axis.

![Pin to scale — Left · right · Merge scales — Shared units · Lock ratio — Price / bar](./assets/controls.svg)

- Right-click a scale to move it to the other side. Moving two axes to one side still leaves two independent mappings.

- **Merge all scales into one** combines the pane’s axes. Different orders of magnitude can compress one series. Pin it to a new scale to separate it again.

- **Right-click price scale → Lock price to bar ratio** couples vertical price distance to bar spacing. Unlock to stretch either axis independently.
