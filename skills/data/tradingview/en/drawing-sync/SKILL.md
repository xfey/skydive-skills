---
name: tradingview-drawing-sync
title: "Drawing sync within a layout and globally"
description: "Set the default scope for new objects and change an existing drawing’s scope."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Sync drawings", "Sync in layout", "Sync globally", "Autosave"]
sources:
  - title: "TradingView · Layouts, charts, drawings, indicators, and their interaction"
    url: "https://www.tradingview.com/support/solutions/43000692404/"
  - title: "TradingView · I want to synchronize my drawing objects instantly"
    url: "https://www.tradingview.com/support/solutions/43000659788/"
  - title: "TradingView · My drawings do not get synchronized across charts or layouts"
    url: "https://www.tradingview.com/support/solutions/43000629998/"
---

# Drawing sync within a layout and globally

**Left toolbar → Sync drawings**. Choose a mode before placing a drawing. For an existing object, select it and open its sync menu.

- **No sync** stores an object on the current chart of the current layout. It reappears when that symbol returns.

- **Sync in layout** shares it with the same symbol across the layout’s cells. Check exchange prefixes when tickers look identical.

![No sync — One chart · In layout — Matching symbol · Global sync — Across layouts](./assets/controls.svg)

- **Sync globally** includes other layouts and newly created layouts using that symbol. Interval visibility filters still apply.

- Enable **Manage layouts → Autosave** for immediate updates across tabs, windows and devices. Otherwise save manually with `⌘S` (`Ctrl+S`).

- Reducing a drawing’s scope removes it from excluded charts. Use the eye icon to hide a drawing while retaining its synchronization setting.
