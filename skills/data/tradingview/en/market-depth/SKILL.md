---
name: tradingview-market-depth
title: "Depth of Market ladder and price step"
description: "Read bid and ask columns and distinguish ladder controls from the order ticket."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["DOM", "Price step", "Working order"]
sources:
  - title: "TradingView · Depth of market (DOM): what it is and how traders can use it"
    url: "https://www.tradingview.com/support/solutions/43000516459/"
  - title: "TradingView · How to use adjustable price step in DOM"
    url: "https://www.tradingview.com/support/solutions/43000765952/"
  - title: "TradingView · How do I get level 2 data?"
    url: "https://www.tradingview.com/support/solutions/43000480004/"
---

# Depth of Market ladder and price step

**Trade → DOM** beside **Order** opens Depth of Market. Full depth requires a compatible Level 2 connection and symbol. A paper account alone cannot supply that feed.

- Read the central price ladder against bid sizes on the left and ask sizes on the right. Empty levels can reflect unavailable depth.

- Scroll vertically to inspect other levels. Click the centering button to return the current price to view.

![DOM — Bid · price · ask · Price step — Group levels · Working order — Row label](./assets/controls.svg)

- Use the **Price step** dropdown above the ladder where available. A larger increment regroups adjacent levels and recalculates displayed sizes.

- Side cells are order controls. On a supported simulated connection, right-click a row to inspect the order types available at that price. Quantity comes from the DOM field.

- An order label aligns with its working price. The × beside that label cancels one order. **CXL ALL** applies to all working orders for the current instrument.
