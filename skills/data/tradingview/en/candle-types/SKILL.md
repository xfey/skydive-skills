---
name: tradingview-candle-types
title: "Hollow, volume and Heikin Ashi candles"
description: "Decode body fill, width and synthetic open and close values."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Hollow candles", "Volume candles", "Heikin Ashi"]
sources:
  - title: "TradingView · Hollow candle charts explained"
    url: "https://www.tradingview.com/support/solutions/43000745270/"
  - title: "TradingView · Understanding volume candle charts"
    url: "https://www.tradingview.com/support/solutions/43000724995/"
  - title: "TradingView · Understanding Heikin Ashi charts"
    url: "https://www.tradingview.com/support/solutions/43000619436/"
---

# Hollow, volume and Heikin Ashi candles

**Top toolbar → Chart type**. Select a candle variant, then double-click a candle to open **Settings → Symbol** for its body, borders and wicks.

- **Hollow candles** leave the body empty when close exceeds open and fill it when close falls below open.

- Color compares close with the previous close. With default colors a filled green body closes below its own open but above the previous close.

![Hollow candles — Close > open · Volume candles — Width reflects volume · Heikin Ashi — OHLC average](./assets/controls.svg)

- **Volume candles** widen with volume. Height and wicks still encode open, high, low and close. Width alone cannot give an exact volume.

- **Heikin Ashi** close averages the four raw prices. Its next open is the midpoint of the preceding synthetic open and close.

- Synthetic highs and lows include the synthetic body and actual extremes. Switch to **Candles** to inspect the original OHLC series.
