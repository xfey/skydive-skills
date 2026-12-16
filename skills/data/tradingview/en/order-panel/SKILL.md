---
name: tradingview-order-panel
title: "Paper order panel and order types"
description: "Compare market, limit, stop and stop-limit ticket fields and status changes."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Order panel", "Market", "Limit", "Stop", "Stop limit"]
sources:
  - title: "TradingView · Paper trading — main functionality"
    url: "https://www.tradingview.com/support/solutions/43000516466/"
  - title: "TradingView · Mastering stop-market orders"
    url: "https://www.tradingview.com/support/solutions/43000754944/"
  - title: "TradingView · Understanding stop-limit orders"
    url: "https://www.tradingview.com/support/solutions/43000754945/"
---

# Paper order panel and order types

**Trade → Paper Trading → Connect → Order**. Dock the order panel beside the chart or undock it as a dialog. Verify the simulated account label.

- Select the symbol and side, then enter **Quantity** in the displayed units. The ticket recalculates trade value and required margin.

- **Market** uses the next available simulated price and has no fixed execution price. **Limit** requires a price and fills only at that price or better.

![Market — Current quote · Limit — Price constraint · Stop-limit — Trigger → limit](./assets/controls.svg)

- **Stop** waits for the trigger and then becomes a market order. Its simulated fill can differ from the stop price.

- **Stop limit** has separate trigger and limit fields. After activation, the limit can remain unfilled. **Time in force** governs duration where offered.

- After submitting to Paper Trading, inspect **Account Manager → Orders** for working, filled or canceled status. A filled quantity appears under **Positions** until offset.
