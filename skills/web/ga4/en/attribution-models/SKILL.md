---
name: ga4-attribution-models
title: "Attribution models and last-click comparison"
description: "Compare fractional channel credit with paid and organic last click for one outcome."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Advertising & Links", "Attribution", "Attribution models", "Model comparison"]
sources:
  - title: "Key event attribution models report"
    url: "https://support.google.com/analytics/answer/10596865?hl=en"
  - title: "Get started with attribution"
    url: "https://support.google.com/analytics/answer/10596866?hl=en"
---

# Attribution models and last-click comparison

**Advertising → Attribution → Attribution models**

1. Open **Key event attribution models** if grouped under Key events. Older layouts use **Model comparison**. Select one key event and date range.

2. Choose the same channel, source or campaign breakdown for both columns. Add a device filter if needed and keep reporting time consistent.

3. Choose **Data-driven** in one model dropdown. It uses path evidence to allocate credit. A channel can receive a fraction of a key event.

![Path → Search → Email → Then Direct · Data-driven → Model estimates → Credit can split · Last click → Email → 100% of credit](./assets/attribution-models.svg)

4. Choose **Paid and organic last click** in the other. The last eligible non-direct channel receives all credit. Direct gets credit when the path is entirely direct.

5. Compare the change in credited key events and revenue by row. This comparison leaves the property’s reporting model unchanged. Retired linear and position-based models are unavailable.
