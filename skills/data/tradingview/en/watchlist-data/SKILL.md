---
name: tradingview-watchlist-data
title: "Advanced watchlist view and TXT exchange"
description: "Configure quote columns and transfer exchange-qualified symbol lists."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Watchlist", "Advanced view", "Upload list", "TXT"]
sources:
  - title: "TradingView · I want to add or remove columns to the watchlist"
    url: "https://www.tradingview.com/support/solutions/43000487210/"
  - title: "TradingView · Watchlist advanced view mode"
    url: "https://www.tradingview.com/support/solutions/43000771546/"
  - title: "TradingView · How to import or export a watchlist"
    url: "https://www.tradingview.com/support/solutions/43000487233/"
---

# Advanced watchlist view and TXT exchange

**Watchlist → … beside the list name**. Enable quote columns such as Last, Change, Change % and Volume. Drag header boundaries to resize.

- Choose **Advanced view** in the upper right. Under **Overview** switch table modes between Price, Performance, Financials and Technicals.

- Group by custom section, exchange or currency. The grouping can carry back to the sidebar. Return to custom sections for manual headers.

![Columns — Last · Chg% · Advanced view — Grouped quotes · TXT — Exchange:ticker](./assets/controls.svg)

- In the quotes table choose **Download list as TXT**. This exports symbol identifiers separately from the displayed metric columns.

- For import prepare a comma-separated `.txt` file with exchange prefixes, for example `NASDAQ:AAPL,NASDAQ:MSFT`.

- Use **Watchlist name ▾ → Upload list…** and select the text file. Check the exchange on similarly named entries to distinguish data feeds.
