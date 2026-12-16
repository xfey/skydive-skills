---
name: tableau-trend-lines
title: "Trend models, confidence bands and fit statistics"
description: "Choose a model family, split fits by color and read model diagnostics for the included marks."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Trend Lines", "R²", "p-value", "Polynomial"]
sources:
  - title: "Tableau · Show Trend Lines"
    url: "https://help.tableau.com/current/pro/desktop/en-us/trendlines_add.htm"
  - title: "Tableau · Apply Advanced Analysis to the View (Analytics Pane)"
    url: "https://help.tableau.com/current/pro/desktop/en-us/environ_workspace_analytics_pane.htm"
---

# Trend models, confidence bands and fit statistics

A trend line models the relationship between the plotted variables at the current mark grain.

1. Drag **Trend Line** from **Analytics** onto a scatter plot. **Linear** fits a constant slope. **Logarithmic** uses log X and **Exponential** models log Y, requiring positive transformed inputs.

2. **Polynomial** accepts degree 2–8. **Power** transforms both axes. Use **Describe Trend Line** to see the fitted equation and excluded marks.

![Linear · Logarithmic · Exponential · Polynomial](./assets/controls.svg)

3. Right-click the line and choose **Edit Trend Lines**. Toggle **Allow a trend line per color** for separate fits. Enable confidence bands where supported.

4. **Describe Trend Model** reports R², the fraction of variation explained on the fitted scale, and a model p-value against a baseline without the numeric trend. Compare fits on the same observations.
