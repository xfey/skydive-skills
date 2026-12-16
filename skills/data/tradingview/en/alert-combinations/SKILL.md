---
name: tradingview-alert-combinations
title: "Multi-condition and watchlist alerts"
description: "Combine conditions for one symbol or evaluate one rule across a changing list."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Add condition", "Timeframes", "Watchlist"]
sources:
  - title: "TradingView · Multi-condition alerts"
    url: "https://www.tradingview.com/support/solutions/43000761492/"
  - title: "TradingView · Watchlist alerts: your trading edge"
    url: "https://www.tradingview.com/support/solutions/43000739708/"
  - title: "TradingView · Learn how to configure alerts"
    url: "https://www.tradingview.com/support/solutions/43000763312/"
---

# Multi-condition and watchlist alerts

**Create alert → Condition → Add condition**. Configure the next condition, click **Add** and select any condition preview to edit it.

- On supported plans combine up to five conditions for the same symbol. All must be true at the same evaluation. The result counts as one technical alert.

- Mix price, indicator and drawing conditions. With different intervals, trigger frequency follows the smallest interval. Strategies are excluded.

![Add condition — Up to 5 · Timeframes — Smallest interval · Watchlist — Per symbol](./assets/controls.svg)

- For multiple symbols use **Watchlist name ▾ → Add alert on the list…** or pick the list in the alert dialog’s **Symbols** field.

- Each symbol triggers independently. Adding a symbol includes it in subsequent checks. Removing it stops checks for that member.

- Set an expiration and choose the available session for the list. Extended includes eligible pre-market and post-market data. Futures use electronic hours.
