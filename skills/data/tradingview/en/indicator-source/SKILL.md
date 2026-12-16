---
name: tradingview-indicator-source
title: "Indicator on indicator and plot sources"
description: "Connect one plot to another study and identify the active source."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Indicator on indicator", "Source", "Plot", "External input"]
sources:
  - title: "TradingView · How to apply an indicator or strategy to another indicator"
    url: "https://www.tradingview.com/support/solutions/43000474048/"
  - title: "TradingView · I see \"The script cannot rely on more than 10 indicators connected in a sequence\" error"
    url: "https://www.tradingview.com/support/solutions/43000602128/"
---

# Indicator on indicator and plot sources

**Source indicator legend → … → Add indicator/Strategy on…**. Select a compatible receiving study. The same command appears on a plot’s context menu.

- If both are already present, open the receiving indicator’s **Settings → Inputs → Source** dropdown.

- Select the source indicator and the exact plot name. A multi-line study can expose several outputs with different values on one bar.

![Source indicator — Two plots · Source — Select one plot · Second indicator — Derived series](./assets/controls.svg)

- For example, an average using a volume plot has volume units. Moving an average into the volume pane alone leaves its source unchanged.

- External plots come from indicators. Strategies can consume supported inputs but cannot supply a plot through this selector. Some studies omit Source entirely.

- Change an upstream input to recalculate dependent plots. To detach a receiver, switch its Source back to a price field such as **Close**.
