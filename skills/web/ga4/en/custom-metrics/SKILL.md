---
name: ga4-custom-metrics
title: "Custom metrics and units of measurement"
description: "Aggregate numeric event parameters with consistent units and access restrictions."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Events & Fields", "Custom metrics", "Create custom metric"]
sources:
  - title: "Create custom metrics"
    url: "https://support.google.com/analytics/answer/14239619?hl=en"
  - title: "About custom dimensions and metrics"
    url: "https://support.google.com/analytics/answer/10075209?hl=en"
---

# Custom metrics and units of measurement

**Admin → Data display → Custom definitions → Custom metrics → Create custom metric**

1. Inspect the event in **DebugView**. Send a numeric value such as `wait_seconds=12`. Use a dimension for categories or numeric-looking identifiers.

2. Enter **Metric name**, a description and the exact **Event parameter**. The parameter key locks on save. A custom metric uses event scope.

3. Choose **Unit of measurement** matching the payload, such as seconds or milliseconds. Normalize mixed units before sending. The same parameter feeds one total across events.

![Event A → wait_seconds → 12 · Event B → wait_seconds → 18 · Total → Seconds → 30](./assets/custom-metrics.svg)

4. For **Currency**, select cost or revenue under **Data type** to apply the corresponding data restrictions. **Save**.

5. After 24–48 hours open **Explore → Metrics → + → Custom**, import the metric and put it in **Values**. Split by Event name to detect unintended contributors.
