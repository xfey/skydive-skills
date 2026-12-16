---
name: power-bi-forecast-anomalies
title: "Line chart forecasts and anomaly detection"
description: "Separate a future confidence band from unusual points in observed history."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Forecast", "Anomaly detection", "Line chart"]
sources:
  - title: "Use the Analytics pane in Power BI | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-analytics-pane"
  - title: "Anomaly detection tutorial for Power BI | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-anomaly-detection"
---

# Line chart forecasts and anomaly detection

These analyses use an ordered time series. Start with one line on a continuous date axis.

1. Select the line chart → **Visualizations → Analytics**. If an option is missing, remove the legend and extra measures and use a date column directly.

2. Expand **Forecast** and add a forecast. Choose **Forecast length** in the appropriate units for the series.

![Observed series and forecast horizon](./assets/controls.svg)

3. Raising **Confidence interval** widens the uncertainty band for the same series. Read the center line separately from its bounds.

4. For historical deviations use a separate line chart with **Anomalies**. Increasing **Sensitivity** generally flags more points.

5. Select a marked point to inspect its expected range. Add candidate dimensions under **Explain by** to compare possible contributors.
