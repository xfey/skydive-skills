---
name: tradingview-symbol-search
title: "Symbol Search and exchange prefixes"
description: "Resolve duplicate tickers and distinguish dated futures from rolling series."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Symbol Search", "Exchange", "Continuous futures"]
sources:
  - title: "TradingView · Symbol search: find any symbol on TradingView"
    url: "https://www.tradingview.com/support/solutions/43000746682/"
  - title: "TradingView · What are 1! and 2! continuous futures contracts?"
    url: "https://www.tradingview.com/support/solutions/43000483493/"
---

# Symbol Search and exchange prefixes

**Supercharts → upper left → Symbol Search**. Click the current ticker or focus the chart and start typing letters.

- Search by company name, ticker or ISIN. Narrow the result tabs to **Stocks**, **Futures** or another asset type.

- Use the exchange filter or type `NASDAQ:AAPL`. The part before the colon identifies the listing or data provider.

![Symbol Search — AAPL · Exchange — NASDAQ:AAPL · Continuous futures — ES1! · ES2!](./assets/controls.svg)

- Check the venue and currency on the result row. Select the row to replace the main series in the active chart.

- Expand the futures root for a specific delivery month. `CME_MINI:ES1!` stitches successive front contracts together.

- `ES2!` tracks the next contract in the sequence. A dated contract keeps its own expiration when the continuous chart rolls.
