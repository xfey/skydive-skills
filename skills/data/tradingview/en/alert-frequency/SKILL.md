---
name: tradingview-alert-frequency
title: "Alert frequency, confirmation and expiration"
description: "Control repeated triggers and distinguish intrabar events from confirmed closes."
app: tradingview
app_name: "TradingView"
app_version: "Desktop & Web"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Only once", "Once per bar", "Once per bar close", "Once per minute", "Expiration"]
sources:
  - title: "TradingView · Differences between alert frequencies"
    url: "https://www.tradingview.com/support/solutions/43000474415/"
  - title: "TradingView · Learn how to configure alerts"
    url: "https://www.tradingview.com/support/solutions/43000763312/"
  - title: "TradingView · Issue with \"Once Per Bar\" alert"
    url: "https://www.tradingview.com/support/solutions/43000741171/"
---

# Alert frequency, confirmation and expiration

**Create alert → Settings → Trigger**. Available frequencies depend on the condition. Simple price comparisons can offer only **Only once** and **Every time**.

- **Only once** stops the alert after its first match. **Every time** permits subsequent qualifying occurrences while active.

- **Once per bar** triggers on the first qualifying update in the selected interval. A second match in that bar is suppressed.

![Only once — Stop after trigger · Once per bar — First match · Once per bar close — Test at close](./assets/controls.svg)

- **Once per bar close** tests at the close. A condition that became true briefly and disappeared before closing will not fire in this mode.

- **Once per minute** allows at most one match per minute where supported. A single 15-minute bar can therefore contain several notifications.

- Set **Expiration** to a date and time or choose **Open-ended alert** if available. Watchlist alerts require an expiration. A stopped alert can end earlier.
