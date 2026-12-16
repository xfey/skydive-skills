---
name: tradingview-fibonacci
title: "Fib retracement and trend-based extension"
description: "Place two or three anchors and calculate custom levels on linear or log scales."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Fib Retracement", "Trend-Based Fib Extension", "Log scale"]
sources:
  - title: "TradingView · Fibonacci retracement drawing tool"
    url: "https://www.tradingview.com/support/solutions/43000518158/"
  - title: "TradingView · Trend-based fib extension drawing tool"
    url: "https://www.tradingview.com/support/solutions/43000518137/"
  - title: "TradingView · Keyboard shortcuts"
    url: "https://www.tradingview.com/support/shortcuts/"
---

# Fib retracement and trend-based extension

**Left toolbar → Gann and Fibonacci tools → Fib Retracement** `⌥F` (`Alt+F`). Pick two endpoints defining the reference move.

- Check the 0 and 1 labels to see the level direction. **Reverse** exchanges the level orientation without repositioning the drawing.

- **Trend-Based Fib Extension** uses points A and B for the measured displacement and C for its new origin. At 1 the full displacement projects from C.

![Fib Retracement — 2 anchors · Trend-Based Fib — 3 anchors · Log levels — 100 → 200 → 400](./assets/controls.svg)

- Double-click → **Style**. Enable a row, enter `0.5` for 50% or `1.25` for 125%, then set line color and price labels.

- Switch to **Logarithmic** `⌥L` (`Alt+L`) and enable **Fib levels based on log scale**. Between 100 and 400, halfway becomes 200 instead of the linear 250.

- Choose **Drawing template → Save as…** to retain custom rows. Recall the template on drawings of the same type.
