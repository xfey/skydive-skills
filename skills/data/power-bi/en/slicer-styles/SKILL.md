---
name: power-bi-slicer-styles
title: "Slicer styles, hierarchies and relative dates"
description: "Match categorical, numeric and rolling date selections to the field type."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Slicer", "Dropdown", "Between", "Relative date", "Hierarchy"]
sources:
  - title: "Slicer visual in Power BI | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-slicer-visual"
  - title: "Add multiple fields to a hierarchy slicer | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/power-bi-slicer-hierarchy-multiple-fields"
  - title: "Create a relative date slicer and filter in Power BI | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/visuals/desktop-slicer-filter-date-range"
---

# Slicer styles, hierarchies and relative dates

A standard slicer's available styles depend on the field and whether it contains multiple levels.

1. Select **Slicer**, add a column and open **Format → Visual → Slicer settings → Options → Style**.

2. Choose **Vertical list** to expose choices or **Dropdown** to conserve space. Selection settings control whether one or several values can remain selected.

![Match the input to the control](./assets/controls.svg)

3. Add ordered fields such as year and month to the same slicer for a hierarchy. Expand a branch to select children without choosing the entire parent.

4. For numeric columns use **Between**. Type endpoints or drag the handles. The interval filters underlying column values before aggregation.

5. Use a date column directly for **Relative date** or the relative options in **Date picker**. A rolling month differs from the last complete calendar month. Published relative dates use UTC.
