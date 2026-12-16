---
name: ga4-data-retention
title: "Data retention for longer explorations"
description: "Extend eligible event history from two to fourteen months and separate user resets from event expiry."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Explore", "Data retention", "Data retention for longer explorations"]
sources:
  - title: "Data retention"
    url: "https://support.google.com/analytics/answer/7667196?hl=en"
  - title: "Get started with Explorations"
    url: "https://support.google.com/analytics/answer/7579450?hl=en"
---

# Data retention for longer explorations

**Admin → Data collection and modification → Data retention**

1. With Editor access check **Event data**. On a standard property change the default **2 months** to **14 months** and **Save** before older events expire.

2. **Explore** depends on retained event and user data. Standard aggregated reports can still show dates missing from a free-form table.

3. Extending applies to data still held. It cannot recover deleted months. Shortening exposes older records to the next monthly deletion.

![Default → 2 months → Event history · Extended → 14 months → Explore · Reset on activity → User identifier → New expiry](./assets/data-retention.svg)

4. Changes take effect after 24 hours. Restore the previous setting inside that window to reverse a mistaken reduction.

5. **Reset user data on new activity** moves the expiry of a returning user’s identifier. Individual events still age out. Large standard properties can be limited to two months.
