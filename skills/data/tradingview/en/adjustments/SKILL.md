---
name: tradingview-adjustments
title: "Dividends, splits and futures back-adjustment"
description: "Distinguish corporate event markers from changes to historical price data."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["ADJ", "Dividends", "Splits", "B-ADJ"]
sources:
  - title: "TradingView · How to adjust data for dividends"
    url: "https://www.tradingview.com/support/solutions/43000590597/"
  - title: "TradingView · What are stock splits and rights issues?"
    url: "https://www.tradingview.com/support/solutions/43000629794/"
  - title: "TradingView · How can I enable backadjustment for continuous futures?"
    url: "https://www.tradingview.com/support/solutions/43000685266/"
---

# Dividends, splits and futures back-adjustment

**Chart settings → Symbol → Data modification**. The available adjustments follow the selected instrument.

- On eligible stocks toggle **Adjust data for dividends** or use **ADJ** where shown. Historical prices then account for distributions.

- **Events → Dividends / Splits** controls markers. Select a split marker for its date and ratio, expressed as new shares to old.

![ADJ — Dividend adjustment · Split — 2 for 1 · B-ADJ — Roll gap offset](./assets/controls.svg)

- A 2-for-1 split puts earlier prices on a half-price basis in a split-adjusted series. Hiding its marker leaves that adjustment intact.

- On a continuous future such as `ES1!`, choose **Adjust for contracts changes** or **B-ADJ**. This shifts previous contracts at each roll.

- The offset uses new minus old daily closes near the switch. A difference of +3 adds three points to earlier history. Availability varies by contract.
