---
name: ga4-report-comparisons
title: "Comparison conditions and saved subsets"
description: "Combine multiple dimension values and compare slices side by side."
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: en
os: [macos, windows, linux]
tags: ["Report Tools", "Add comparison", "+ Create new"]
sources:
  - title: "Apply comparisons to reports"
    url: "https://support.google.com/analytics/answer/9269518?hl=en"
---

# Comparison conditions and saved subsets

**Reports → Open a report → Add comparison → + Create new**

1. Use the comparison control above the report. Select a saved comparison or start a new one. Keep **All Users** as the reference series.

2. Choose **Dimension → Platform** and an exact match. Select Android and iOS. Multiple values inside one condition use OR.

3. Click **+ Add new condition** and select **Country → Japan**. Up to five conditions combine with AND. Partial text matches are case sensitive.

![Condition 1 → Android OR iOS → Platform · Condition 2 → Country = JP → AND · Comparison → Japan → App traffic](./assets/report-comparisons.svg)

4. Click **Apply**. Compare the colored series. Users can fall into multiple comparisons, so summing their counts can overstate the total.

5. For reuse, an Editor can open **Admin → Data display → Comparisons → New comparison**, set the rules, then **Save**, name it and **Confirm**. The report chip’s × removes the current comparison.
