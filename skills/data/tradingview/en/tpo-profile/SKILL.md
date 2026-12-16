---
name: tradingview-tpo-profile
title: "Time Price Opportunity profiles"
description: "Control the time blocks and price rows that make up a TPO distribution."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Block size", "Ticks per row", "TPO POC"]
sources:
  - title: "TradingView · Time price opportunity charts explained"
    url: "https://www.tradingview.com/support/solutions/43000725590/"
  - title: "TradingView · Time price opportunity (TPO) indicator"
    url: "https://www.tradingview.com/support/solutions/43000713306/"
---

# Time Price Opportunity profiles

**Chart type → Time Price Opportunity (TPO) → Settings → Symbol**. Set **Period** to determine when each new profile begins.

- **Block size** subdivides the period. Each letter identifies one subperiod and appears once in each price row visited in that block.

- Choose automatic **Row size** or manual **Ticks per row**. Four ticks at 0.25 combine into a row one price unit high.

![Block size — A · B · C · Ticks per row — Price bins · TPO POC — Most blocks](./assets/controls.svg)

- Use **Split by blocks** to see the time sequence. Collapse the profile to compare the number of blocks horizontally at each price.

- Enable **POC** for the row with the most blocks. **VAH** and **VAL** bound the value area calculated from the chosen percentage of blocks.

- An accompanying **Volume profile** counts volume by price. Its POC can differ even when the row boundaries match.
