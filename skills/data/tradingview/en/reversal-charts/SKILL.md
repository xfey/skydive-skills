---
name: tradingview-reversal-charts
title: "Kagi, Point & Figure and Line Break"
description: "Identify what triggers a turn, a new column or a new line."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Kagi", "Point & Figure", "Line Break"]
sources:
  - title: "TradingView · Learn to use Kagi charts"
    url: "https://www.tradingview.com/support/solutions/43000502272/"
  - title: "TradingView · Learn using point and figure charts"
    url: "https://www.tradingview.com/support/solutions/43000502276/"
  - title: "TradingView · Introduction to line break charts"
    url: "https://www.tradingview.com/support/solutions/43000502273/"
---

# Kagi, Point & Figure and Line Break

**Chart type → Kagi / Point & Figure / Line Break**. Open **Settings → Symbol** after switching to see the relevant reversal controls.

- **Kagi** extends a vertical segment while price moves in its current direction. A move back by the reversal amount starts a connecting shoulder or waist.

- Choose a fixed traditional amount or ATR sizing. Line thickness can change when a prior shoulder or waist is crossed independently of the turn.

![Kagi — Reversal amount · Point & Figure — 3 boxes · Line Break — 3 prior lines](./assets/controls.svg)

- **Point & Figure** stacks X marks for increases and O marks for decreases. Box size defines one vertical increment.

- Multiply box size by reversal amount for the move needed to start the opposite column. A box of 2 and reversal of 3 require 6 price units.

- **Line Break → Number of lines** sets a lookback in completed lines. At 3, a reversal close must clear the opposite extreme of the last three lines. Closes inside the range add no line.
