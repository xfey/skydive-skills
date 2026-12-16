---
name: numbers-pivot-charts
title: "Pivot charts from totals and value fields"
description: "Plot a chosen summary level and redirect the chart when the pivot layout changes."
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: en
os: [macos]
tags: ["Pivot Chart", "Grand Total", "Edit Data References"]
sources:
  - title: "Select data to make a chart in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/select-data-to-make-a-chart-tan1c3c6123b/mac"
  - title: "Modify chart data in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/modify-chart-data-tan72719392/mac"
  - title: "Refresh a pivot table in Numbers on Mac · Apple Support"
    url: "https://support.apple.com/guide/numbers/refresh-a-pivot-table-tanaac8c7972/mac"
---

# Pivot charts from totals and value fields

Plot a chosen summary level and redirect the chart when the pivot layout changes.

1. Select a populated pivot cell at the level to plot. A **Total** cell targets group results, while **Grand Total** represents the overall aggregation.

2. Click **Chart** in the toolbar, choose **2D Charts**, **3D Charts** or **Interactive**, then click a chart style.

3. Select the chart and click **Edit Data References**. Click a dot for any column to choose which Column, Row or Value data to plot.

![Pivot → Rows · Values → Total · Selection → Total cells → Series · Chart → Refresh → Linked data](./assets/diagram.svg)

4. Click **Done** after adjusting the references. If both detail and total values appear, reselect the intended summary level to avoid counting the same contribution twice.

5. When original records change, select the pivot and click `Organize > Pivot Options > Refresh`. The linked chart follows the refreshed pivot values.
