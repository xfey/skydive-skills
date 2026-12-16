---
name: tableau-calculation-grain
title: "Row formulas, aggregate ratios and ATTR"
description: "Control when division and null handling occur and detect multiple dimension values within a mark."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Calculated field", "ATTR", "IFNULL", "ZN"]
sources:
  - title: "Tableau · Get Started with Calculations"
    url: "https://help.tableau.com/current/pro/desktop/en-us/calculations_calculatedfields_create.htm"
  - title: "Tableau · Aggregate Functions"
    url: "https://help.tableau.com/current/pro/desktop/en-us/calculations_calculatedfields_aggregate_create.htm"
  - title: "Tableau · Logical Functions"
    url: "https://help.tableau.com/current/pro/desktop/en-us/functions_functions_logical.htm"
  - title: "Tableau · Data Aggregation in Tableau"
    url: "https://help.tableau.com/current/pro/desktop/en-us/calculations_aggregation.htm"
---

# Row formulas, aggregate ratios and ATTR

A row formula runs before the view groups records. An aggregate formula runs at the mark’s grain.

1. Open **Analysis → Create Calculated Field**. Use `IF [B] <> 0 THEN [A]/[B] END` for individual ratios. Choose **Average** on the resulting pill to weight valid rows equally.

2. For a ratio of totals enter `IF SUM([B]) <> 0 THEN SUM([A])/SUM([B]) END`. The pill displays `AGG`. Keep both operands at compatible aggregation levels.

![Rows · Mean of ratios · Ratio of totals](./assets/controls.svg)

3. Use `ATTR([Key])` to return the sole non-null value in a mark. An asterisk signals several values. Add the key to **Detail** to separate them.

4. `IFNULL([A],[B])` substitutes a fallback. `AVG(ZN([A]))` counts nulls as zero, while `ZN(AVG([A]))` retains the non-null average and replaces a null result.
