---
name: tradingview-alert-conditions
title: "Price, indicator and drawing alerts"
description: "Select a series, operator and boundary for a server-side alert."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Crossing", "Entering channel", "Drawing alert"]
sources:
  - title: "TradingView · Learn how to configure alerts"
    url: "https://www.tradingview.com/support/solutions/43000763312/"
  - title: "TradingView · Getting started with technical alerts"
    url: "https://www.tradingview.com/support/solutions/43000763315/"
  - title: "TradingView · Keyboard shortcuts"
    url: "https://www.tradingview.com/support/shortcuts/"
---

# Price, indicator and drawing alerts

**Top toolbar → Create alert** `⌥A` (`Alt+A`). Set **Symbols** and **Condition**. The price scale’s + menu can prefill a level.

- Choose **Price → Crossing** for either direction. **Crossing up** and **Crossing down** limit the transition. **Greater than** tests a state.

- For an indicator choose its name and output plot in Condition. Select the comparison value or second series and confirm the calculation interval.

![Crossing — Either direction · Entering channel — Outside → inside · Drawing alert — Moving boundary](./assets/controls.svg)

- Set two bounds for **Entering channel** or **Exiting channel**. **Inside channel** and **Outside channel** test location even without a fresh transition.

- Right-click a supported line → **Add alert on…** to test against its level at each time. A sloped line changes the comparison level as time passes.

- Choose trigger, expiration and notifications, then **Create**. Indicator, drawing and channel conditions count as technical alerts.
