---
name: tradingview-fixed-volume-profile
title: "Fixed Range Volume Profile and value area"
description: "Define the FRVP sample, bin volume by price and locate POC, VAH and VAL."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["FRVP", "POC", "VAH", "VAL", "Value area"]
sources:
  - title: "TradingView · Fixed range volume profile drawing tool"
    url: "https://www.tradingview.com/support/solutions/43000707985/"
  - title: "TradingView · Fixed Range Volume Profile indicator"
    url: "https://www.tradingview.com/support/solutions/43000480324/"
  - title: "TradingView · Volume profile indicators: basic concepts"
    url: "https://www.tradingview.com/support/solutions/43000502040/"
---

# Fixed Range Volume Profile and value area

**Left toolbar → Forecasting and measurement tools → Fixed Range Volume Profile (FRVP)**. Click the first and last bars of the sample.

- Drag either endpoint to recalculate. In **Inputs**, leave **Extend right** off for a fixed sample or enable it to include bars beyond the second anchor.

- **Rows layout → Number of rows** targets a row count. Rounding to whole ticks can change the count. **Ticks per row** fixes row height instead.

![Fixed range — Start → end · Row size — Ticks per row · Value area — VAH · POC · VAL](./assets/controls.svg)

- The histogram extends horizontally at each price. **POC** (point of control) marks the row with the most volume.

- **Value area volume** specifies the share included around the POC, commonly 70%. **VAH** and **VAL** mark its high and low boundaries.

- Use **Style** for line visibility and histogram placement. Changing the sample can change the lower timeframe used to build the profile.
