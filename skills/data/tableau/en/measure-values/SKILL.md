---
name: tableau-measure-values
title: "Measure Names, Measure Values and shared axes"
description: "Build a multi-measure crosstab or draw several measures on a single continuous scale."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Measure Names", "Measure Values", "Combined axis"]
sources:
  - title: "Tableau · Measure Values and Measure Names"
    url: "https://help.tableau.com/current/pro/desktop/en-us/datafields_understanddatawindow_meavalues.htm"
  - title: "Tableau · Use Axes and Multiple Measures in a View"
    url: "https://help.tableau.com/current/pro/desktop/en-us/multiple_measures.htm"
---

# Measure Names, Measure Values and shared axes

**Measure Names** identifies the measures. **Measure Values** holds their individual aggregations on an editable card.

1. For a crosstab place a dimension on **Rows**, **Measure Names** on **Columns** and **Measure Values** on **Text**.

2. Filter **Measure Names** to limit columns. Drag pills on the **Measure Values** card to change order and set each pill’s aggregation separately.

![Measure Values · Measure Names · Shared axis](./assets/controls.svg)

3. For a combined axis start with one continuous measure. Drag the second directly onto the existing axis until the double ruler appears, then release.

4. Use **Measure Names** on **Color** to separate series. The shared scale suits comparable units. Dropping beside the pill creates a separate pane instead.
