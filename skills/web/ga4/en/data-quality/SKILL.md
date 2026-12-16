---
name: ga4-data-quality
title: "Sampling, privacy thresholds and data quality"
description: "Read the quality indicator and choose a date adjustment that addresses the actual limitation."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Report Tools", "Open exploration", "Data quality indicator (upper right)", "Sampling", "Thresholding"]
sources:
  - title: "Get started with Explorations"
    url: "https://support.google.com/analytics/answer/7579450?hl=en"
  - title: "About data thresholds"
    url: "https://support.google.com/analytics/answer/9383630?hl=en"
  - title: "About data sampling"
    url: "https://support.google.com/analytics/answer/13331292?hl=en"
---

# Sampling, privacy thresholds and data quality

**Explore → Open exploration → Data quality indicator (upper right)**

1. Hover or click the green check or colored shield. Green indicates all available data. Warnings can be yellow, orange or red depending on the view. Read the message and percentage before diagnosing missing data.

2. **Sampling** estimates results from a subset of events. For standard properties, event-level queries have a 10 million event limit. Check the share of available data used. Shorten the date range to reduce events queried, then reopen the indicator.

3. **Thresholding** withholds small groups to protect privacy. Widen the date range or remove granular demographic breakdowns. A hidden value cannot be interpreted as zero.

![Sampling → Too many events → Shorter range · Thresholding → Too few users → Wider range · (other) → Too many keys → Coarser dimension](./assets/data-quality.svg)

4. A report’s `(other)` row groups excess distinct values. Use a coarser dimension. For an incompatible request replace conflicting fields instead of changing dates.

5. If old dates alone are blank, inspect **Admin → Data collection and modification → Data retention**. Extending retention cannot recover deleted event history.
