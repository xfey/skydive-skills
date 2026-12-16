---
name: tableau-trellis
title: "Small multiples with a wrapping trellis"
description: "Wrap a sorted member list into a fixed number of columns and compare panels with common axes."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Trellis", "INDEX", "Specific Dimensions"]
sources:
  - title: "Tableau · Table Calculation Functions"
    url: "https://help.tableau.com/current/pro/desktop/en-us/functions_functions_tablecalculation.htm"
  - title: "Tableau · Table Calculations"
    url: "https://help.tableau.com/current/pro/desktop/en-us/calculations_tablecalculations.htm"
  - title: "Tableau · Edit Axes"
    url: "https://help.tableau.com/current/pro/desktop/en-us/formatting_editaxes.htm"
  - title: "Tableau · Writing Calculations"
    url: "https://help.tableau.com/current/pro/desktop/en-us/functions_operators.htm"
  - title: "Tableau · Create Parameters"
    url: "https://help.tableau.com/current/pro/desktop/en-us/parameters_create.htm"
---

# Small multiples with a wrapping trellis

Two discrete table calculations assign each member a column and row without hard-coded group lists.

1. Start with a line over time and put the panel dimension on **Detail**. Create a positive integer parameter `[Width]` for the column count.

2. Create `(INDEX()-1) % [Width]` and `INT((INDEX()-1)/[Width])`. Make both discrete and place them first on **Columns** and **Rows** respectively.

![INDEX() · Width = 3 · Small multiples](./assets/controls.svg)

3. For both choose **Edit Table Calculation → Specific Dimensions**. Check the panel dimension only and give both the same sort. Missing members at some dates can shift indices.

4. Use a stable numeric panel index in place of `INDEX()` for sparse data. Hide the position headers and choose a uniform range in **Edit Axis** for direct height comparisons.
