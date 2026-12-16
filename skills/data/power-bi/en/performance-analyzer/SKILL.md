---
name: power-bi-performance-analyzer
title: "Performance Analyzer timings and DAX replay"
description: "Separate model latency, rendering and waiting before editing a visual query."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Performance Analyzer", "Copy query", "DAX query view"]
sources:
  - title: "Use Performance Analyzer to examine report performance | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/performance-analyzer"
  - title: "Work with DAX query view | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/dax-query-view"
---

# Performance Analyzer timings and DAX replay

Performance Analyzer records visual activity in milliseconds for a refresh or interaction.

1. In **Report view → Optimize → Performance Analyzer**, choose **Start recording**. Select **Refresh visuals** or make a single slicer change, then **Stop**.

2. Expand a visual. **DAX query** measures the model round trip. **Direct query** can identify time waiting for an external source.

![Recorded visual · 500 ms](./assets/controls.svg)

3. **Visual display** includes drawing and image retrieval. **Other** includes preparation, queuing and background tasks. Overlapping waits make summed durations misleading.

4. Use **Copy query** or **Run in DAX query view**. Keep generated filters and groupings fixed while testing an alternate `DEFINE MEASURE`.

5. Compare results and timings under similar cache conditions. If display dominates, reduce rendered marks and record the visual again. Query replay excludes painting.
