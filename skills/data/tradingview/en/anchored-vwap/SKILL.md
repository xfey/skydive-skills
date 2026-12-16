---
name: tradingview-anchored-vwap
title: "Anchored VWAP start point and weighting"
description: "Move the calculation origin and read the cumulative volume-weighted line."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Anchored VWAP", "AVWAP", "Volume weighting"]
sources:
  - title: "TradingView · Anchored VWAP drawing tool"
    url: "https://www.tradingview.com/support/solutions/43000669764/"
  - title: "TradingView · Volume Weighted Average Price (VWAP)"
    url: "https://www.tradingview.com/support/solutions/43000502018/"
---

# Anchored VWAP start point and weighting

**Left toolbar → Forecasting and measurement tools → Anchored VWAP**. Click the bar where accumulation should begin.

- One anchor defines the start. The curve continues through subsequent bars as new data arrives. No second endpoint is required.

- Each value divides cumulative price times volume by cumulative volume from the anchor. Larger-volume bars contribute proportionally more.

![Anchor — First included bar · VWAP — Σ(P × V) / ΣV · Re-anchor — Rebuild totals](./assets/controls.svg)

- Select the line and drag its first handle to another bar. All cumulative sums restart there, so later points can also change.

- Double-click the curve to change color and thickness. To compare two origins, place another anchored drawing and give it a distinct stroke.

- Check the feed’s volume field if the curve is absent. A zero cumulative denominator gives no defined average. Session and interval changes alter the input bars.
