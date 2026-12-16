---
name: libreoffice-calc-pivot-chart
title: "Pivot charts and field buttons"
description: "Link a chart to a pivot table and filter its displayed series."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "Pivot Chart", "Pivot Table", "Field Buttons"]
sources:
  - title: "Creating Pivot Charts"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/pivotchart_create.html"
  - title: "Editing Pivot Charts"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/pivotchart_edit.html"
  - title: "Pivot Chart Update"
    url: "https://help.libreoffice.org/latest/en-US/text/scalc/guide/pivotchart_update.html"
---

# Pivot charts and field buttons

Click inside a pivot table before choosing `Insert > Chart`. Calc detects the pivot source automatically.

1. Select a chart type and titles. Categories and series come from the pivot layout, so the wizard omits ordinary range editing.

2. Use field buttons on the chart to include or exclude items. The linked pivot table reflects the filter too.

![Source · Pivot table · Pivot chart](./assets/calc-pivot-chart.svg)

3. Change the table’s row and column fields to reorganize the plotted series. Double-click the chart for axis and legend formatting.

4. Use `Data > Pivot Table > Refresh` on the table after underlying records change. The chart follows the refreshed summary.
