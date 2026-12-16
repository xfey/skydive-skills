---
name: tradingview-object-tree
title: "Object Tree folders, locks and visual order"
description: "Organize nested drawing groups and move objects in front of or behind plots."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Object Tree", "Drawing group", "Visual order"]
sources:
  - title: "TradingView · How to create nested groups of drawings?"
    url: "https://www.tradingview.com/support/solutions/43000795451/"
  - title: "TradingView · How can I change the visual order/layer of indicators, drawings & candles?"
    url: "https://www.tradingview.com/support/solutions/43000474299/"
  - title: "TradingView · How to restore hidden drawings/indicators/charts?"
    url: "https://www.tradingview.com/support/solutions/43000484389/"
---

# Object Tree folders, locks and visual order

**Right toolbar → Object Tree and Data Window → Object Tree**. Expand the active pane to find its drawings, series and indicators.

- Use `⌘` + click (`Ctrl` + click) for separate drawings or `Shift` + click for a contiguous range. Choose **Create a group of drawings**.

- Rename the folder and drag other drawings onto its header. Dropping another group there nests it and adopts the parent’s sync mode.

![Object Tree — Multi-select · Drawing group — Hide · lock · Visual order — Front to back](./assets/controls.svg)

- Use the group’s eye or padlock to hide or lock all members. Collapsing the folder only shortens the tree list.

- Reorder rows within a pane or use **Visual order → Bring to front / Send to back** on an object to change what covers it.

- To dismantle a folder while keeping the objects, move its contents out or ungroup them. Deleting a parent deletes its nested drawings too.
