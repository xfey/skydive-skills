---
name: tradingview-screener-export
title: "Saved screens, result lists and CSV export"
description: "Keep a reusable query separate from a fixed selection or downloaded table."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Save screen", "Watchlist", "Export screen results", "CSV"]
sources:
  - title: "TradingView · How to create, save and update a custom screen"
    url: "https://www.tradingview.com/support/solutions/43000718804/"
  - title: "TradingView · How to export screener data"
    url: "https://www.tradingview.com/support/solutions/43000474432/"
  - title: "TradingView · How to add the Screener search results to the Watchlist"
    url: "https://www.tradingview.com/support/solutions/43000473930/"
---

# Saved screens, result lists and CSV export

**Screener → screen name ▾ → Create new screen** `Shift+N`. Configure the filters, active column set, sort direction and view.

- Choose **Save screen** `⌘S` (`Ctrl+S`) and name it. The template stores both active and inactive filter buttons alongside the table configuration.

- Use **Open screen…** or `.` with screener focus. The saved criteria run against current data, so membership can change.

![Save screen — Rules + columns · Watchlist — Selected rows · Export results — CSV snapshot](./assets/controls.svg)

- Select rows with `Shift` + click or `⌘` + click (`Ctrl` + click). Right-click → **Add selected symbols to watchlist** and choose a destination.

- The watchlist keeps those symbols as its own entries. Subsequent changes in the screen do not rewrite that selection.

- For a CSV snapshot, set the columns and filters, then open **Screen name ▾ → Export screen results**. The export uses the results table, separate from the selected-row command.
