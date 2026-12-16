---
name: tradingview-color-flags
title: "Color flags and shared flagged lists"
description: "Collect symbols by flag color across watchlists and screener results."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Flag symbol", "Flagged lists", "Watchlist filter"]
sources:
  - title: "TradingView · How to add the Screener search results to the Watchlist"
    url: "https://www.tradingview.com/support/solutions/43000473930/"
  - title: "TradingView · How to scan watchlist or flagged list?"
    url: "https://www.tradingview.com/support/solutions/43000724549/"
  - title: "TradingView · Keyboard shortcuts"
    url: "https://www.tradingview.com/support/shortcuts/"
---

# Color flags and shared flagged lists

**Watchlist → hover a symbol → flag beside the ticker**. Open the flag’s color menu to select an available color.

- With focus in the watchlist or screener, `⌥Enter` (`Alt+Enter`) flags or unflags the selected symbol. On a chart the shortcut maximizes the cell.

- Open the watchlist name menu and choose the matching colored list. Flags from the screener appear here automatically.

![Flag symbol — ⌥Enter / Alt+Enter · Flagged lists — One color per symbol · Watchlist filter — Compatible rows](./assets/controls.svg)

- A symbol has one flag color at a time. Changing its color moves it between flagged lists while preserving normal watchlist membership.

- For a contiguous selection use `Shift` + click. For separate rows use `⌘` + click (`Ctrl` + click), then choose a common flag from the row menu.

- In **Screener → Watchlist** pick the color list. Only symbols matching the screener’s asset type appear, so a mixed list can yield fewer rows.
