---
name: power-bi-analytics-lines
title: "Reference lines, trends and error bars"
description: "Compare a series with a fixed target, a dynamic statistic or per-point bounds."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Analytics", "Constant line", "Trend line", "Error bars"]
sources:
  - title: "Use the Analytics pane in Power BI | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-analytics-pane"
  - title: "Line charts in Power BI | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-line-chart"
---

# Reference lines, trends and error bars

The Analytics pane changes with chart type and axis configuration.

1. Select a supported chart → **Visualizations → Analytics**. Expand a line type and select **+ Add**. Name each line and enable its data label.

2. Use a **Y-axis constant line** for a horizontal threshold. An **Average line** recomputes for the chosen measure when filters change.

![Interval around 80](./assets/controls.svg)

3. On a supported time axis a **Trend line** shows overall direction. Style it separately from the observed series.

4. For **Error bars → By field**, select lower and upper fields. **Absolute** uses endpoints, **Relative** uses distances from the plotted value.

5. **By percentage** derives distances from the measure. At 80, symmetric 10% bounds span 72 to 88.
