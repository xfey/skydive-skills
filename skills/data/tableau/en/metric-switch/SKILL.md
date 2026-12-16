---
name: tableau-metric-switch
title: "Measure switching and dynamic axis titles"
description: "Map parameter keys to aggregate formulas and keep the axis title aligned with the selected measure."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Parameter", "CASE", "Axis title"]
sources:
  - title: "Tableau · Example – Swap Measures Using Parameters"
    url: "https://help.tableau.com/current/pro/desktop/en-us/parameters_swap.htm"
  - title: "Tableau · Create Parameters"
    url: "https://help.tableau.com/current/pro/desktop/en-us/parameters_create.htm"
  - title: "Tableau · Use Dynamic Axis Titles"
    url: "https://help.tableau.com/current/pro/desktop/en-us/dynamic_axis_titles.htm"
---

# Measure switching and dynamic axis titles

A single calculated measure preserves the shelf layout while its expression changes with a list parameter.

1. In **Data → Create Parameter** make a string list `[Metric]` with stored values `Total` and `Mean`. Provide readable **Display As** labels and choose **Show Parameter**.

2. Choose **Analysis → Create Calculated Field**. Enter `CASE [Metric] WHEN 'Total' THEN SUM([Value]) WHEN 'Mean' THEN AVG([Value]) END`. Compare stored keys and return compatible types.

![Metric · Total · Mean](./assets/controls.svg)

3. Put the calculation on **Rows**. Right-click the axis, choose **Edit Axis** and select the parameter under **Axis Titles → Parameter**.

4. One pill shares a number format across branches. For incompatible formats such as counts and percentages, use separate formatted sheets controlled by the same parameter.
