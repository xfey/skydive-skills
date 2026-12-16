---
name: tradingview-renko-range
title: "Renko bricks and Range bars"
description: "Set a brick size or tick range and distinguish projections from completed bars."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Renko", "ATR", "Range"]
sources:
  - title: "TradingView · Understanding Renko charts"
    url: "https://www.tradingview.com/support/solutions/43000502284/"
  - title: "TradingView · Understanding range charts"
    url: "https://www.tradingview.com/support/solutions/43000474007/"
  - title: "TradingView · Custom chart intervals — personalizing your analysis"
    url: "https://www.tradingview.com/support/solutions/43000543883/"
---

# Renko bricks and Range bars

**Chart type → Renko → Settings → Symbol**. Select a box assignment method. Each brick represents a price step and can span an irregular duration.

- **Traditional** takes an absolute box size. With size 2, a continuation from 100 needs 102. A standard reversal spans two box sizes from the prior close.

- **ATR** derives size from Average True Range over the specified length. **Percentage (LTP)** uses the latest price and rounds to a minimum tick.

![Renko — Fixed box · ATR — Variable sizing · Range — 10 × 0.25 = 2.5](./assets/controls.svg)

- Choose **Close** or **OHLC** as the source where available. A finer source interval can change historical bricks because intrabar paths are reconstructed.

- For **Chart type → Range**, set the range on the interval menu. `10R` at a tick size of 0.25 represents 2.5 price units.

- Projection bars can change before confirmation. Count completed bars separately and read their timestamps to recover elapsed time.
