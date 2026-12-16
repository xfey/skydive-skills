---
name: tradingview-position-drawing
title: "Long and Short Position drawing inputs"
description: "Read entry, target, stop, risk/reward and calculated quantity on a chart drawing."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Long Position", "Short Position", "Risk/reward", "Account size"]
sources:
  - title: "TradingView · How to use long and short position drawing tools"
    url: "https://www.tradingview.com/support/solutions/43000475660/"
  - title: "TradingView · Long position drawing tool"
    url: "https://www.tradingview.com/support/solutions/43000517002/"
  - title: "TradingView · Short position drawing tool"
    url: "https://www.tradingview.com/support/solutions/43000516992/"
---

# Long and Short Position drawing inputs

**Left toolbar → Forecasting and measurement tools → Long Position / Short Position**. Click to place the entry reference. This creates a drawing only.

- Drag the target and stop edges independently. Long places the target above entry and stop below. Short reverses their vertical positions.

- Double-click → **Inputs** to enter precise prices. The risk/reward label divides absolute target distance by absolute stop distance from entry.

![Long Position — Target above · Short Position — Target below · Quantity — Risk ÷ unit loss](./assets/controls.svg)

- Set **Account size** and **Risk** as an amount or percentage. A percentage produces a risk amount equal to account size times that percentage.

- Risk-based quantity equals risk amount divided by stop distance, point value and lot size. A zero stop distance leaves this division undefined.

- The displayed **Qty** uses the smaller of this result and the leverage cap, then applies quantity precision. **Style → Always show stats** keeps the labels visible after deselection.
