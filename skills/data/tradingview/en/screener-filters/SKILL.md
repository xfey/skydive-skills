---
name: tradingview-screener-filters
title: "Stock, crypto and forex screener filters"
description: "Select the instrument universe and combine numeric and technical conditions."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Stock Screener", "Crypto Coins", "Forex Screener", "Filters"]
sources:
  - title: "TradingView · TradingView screeners walkthrough"
    url: "https://www.tradingview.com/support/solutions/43000718885/"
  - title: "TradingView · How to use filters in screener"
    url: "https://www.tradingview.com/support/solutions/43000718745/"
  - title: "TradingView · Forex Screener"
    url: "https://www.tradingview.com/forex-screener/"
---

# Stock, crypto and forex screener filters

**Products → Screeners → Stocks / Crypto coins** or **Supercharts → right toolbar → Screeners**. For currency pairs open the dedicated [Forex Screener](https://www.tradingview.com/forex-screener/).

- Choose markets or exchanges in Stocks. Crypto Coins lists assets, while CEX and DEX pairs identify specific markets. Forex rows distinguish base and quote currency.

- In the new screener, use **Screen name → Open screen…** for popular presets. Forex’s separate interface uses its own **Filters** panel.

![Market — Stocks · coins · FX · Filters — Shift + F · Conditions — Match all](./assets/controls.svg)

- Choose **+** on the filter bar or `Shift+F`. Pick a numeric field, then its preset or **Manual setup** for a comparator and range bounds.

- Add a technical field such as RSI and set length and interval where available. Active filters intersect. A column showing the same metric can use another interval.

- Click **Reset** to deactivate a condition while keeping its button. The bin removes it. An empty table can indicate incompatible markets or disjoint ranges.
