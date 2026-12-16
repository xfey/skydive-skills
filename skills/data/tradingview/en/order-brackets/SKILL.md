---
name: tradingview-order-brackets
title: "Simulated brackets and draggable order lines"
description: "Attach TP and SL legs, move projected levels and inspect their linked state."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Brackets", "Take Profit", "Stop Loss", "Order lines"]
sources:
  - title: "TradingView · Order brackets"
    url: "https://www.tradingview.com/support/solutions/43000754951/"
  - title: "TradingView · I want to use brackets on the chart"
    url: "https://www.tradingview.com/support/solutions/43000659802/"
  - title: "TradingView · Chart trading on TradingView: key features and advantages"
    url: "https://www.tradingview.com/support/solutions/43000766334/"
---

# Simulated brackets and draggable order lines

**Paper Trading → Order panel → Take Profit / Stop Loss**. Enable either or both bracket legs for a supported simulated order.

- Set **TP** and **SL** by price or distance where available. The projected lines show the parent and each attached level before submission.

- For an existing simulated order or position, hover its chart label and drag the TP or SL handle to a price. Confirm the modification if prompted.

![Brackets — TP · SL · Move together — Shift + drag · Linked exits — Fill → cancel](./assets/controls.svg)

- Drag the working order line to revise its price. Hold `Shift` while dragging to move an order and its brackets together, preserving their offsets.

- After the parent fills, the linked exits apply to the resulting simulated position. Execution of one linked exit cancels the other.

- Check **Orders** for each leg’s state. If labels are hidden, enable order and position display under **Chart settings → Trading**.
