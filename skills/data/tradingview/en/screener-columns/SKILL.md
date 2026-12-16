---
name: tradingview-screener-columns
title: "Column sets, timeframes and auto-refresh"
description: "Compare the same field over multiple intervals and control table refresh timing."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Column sets", "Column settings", "Auto refresh"]
sources:
  - title: "TradingView · Working with tables"
    url: "https://www.tradingview.com/support/solutions/43000718744/"
  - title: "TradingView · How do I change the timeframe in the screener?"
    url: "https://www.tradingview.com/support/solutions/43000723616/"
  - title: "TradingView · TradingView screeners walkthrough"
    url: "https://www.tradingview.com/support/solutions/43000718885/"
---

# Column sets, timeframes and auto-refresh

**Screener → Table view → column set menu**. Start with a preset such as **Overview** or **Performance** to populate the header.

- Click **+** at the right of the header or press `Shift+C`. Search a field and select it to append a column.

- Open **Column settings…** from a header. Add Change % twice, once at 1D and once at 1W, to show separate periods on one row.

![Column sets — Shift + C · Column settings — 1D · 1W · Auto refresh — 10 s · 1 min · off](./assets/controls.svg)

- Filters and table columns each carry their own parameters. Changing a column’s period leaves the filter period intact.

- Drag headers to reorder. Select ascending or descending sort from the desired header. Removing a column leaves its corresponding filter active.

- Open screener **Settings → Auto refresh**. Select 10 seconds, 1 minute or never where available. Refresh cadence cannot remove an exchange data delay.
