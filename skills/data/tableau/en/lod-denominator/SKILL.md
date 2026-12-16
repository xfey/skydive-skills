---
name: tableau-lod-denominator
title: "Stable denominators and repeated LOD values"
description: "Compare each mark with a fixed population and avoid double-counting a coarser result."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Percent of Total", "FIXED", "Context", "Replication"]
sources:
  - title: "Tableau · Filters and Level of Detail Expressions"
    url: "https://help.tableau.com/current/pro/desktop/en-us/calculations_calculatedfields_lod_filters.htm"
  - title: "Tableau · Reconcile Level of Detail Expressions with the View Level of Detail"
    url: "https://help.tableau.com/current/pro/desktop/en-us/calculations_calculatedfields_lod_replication.htm"
  - title: "Tableau · Tableau's Order of Operations"
    url: "https://help.tableau.com/current/pro/desktop/en-us/order_of_operations.htm"
  - title: "Tableau · Get Started with Calculations"
    url: "https://help.tableau.com/current/pro/desktop/en-us/calculations_calculatedfields_create.htm"
---

# Stable denominators and repeated LOD values

A table-wide FIXED expression provides a denominator that survives ordinary dimension filtering.

1. In **Analysis → Create Calculated Field** name `{ FIXED : SUM([Value]) }` as `[Base]`. Omitting dimensions defines one result for the population.

2. Create `IF MIN([Base]) <> 0 THEN SUM([Value])/MIN([Base]) END`. The minimum takes a single copy of the repeated constant at each mark.

![All members · Dimension filter · Context filter](./assets/controls.svg)

3. Place the ratio on **Label** and format as **Percentage**. Filter an ordinary dimension. The remaining labels can add up to less than 100%.

4. Use **Add to Context** to recompute the base for a subset. For shares among visible marks instead use **Quick Table Calculation → Percent of Total** and choose the partition.
