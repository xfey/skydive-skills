---
name: tableau-lod-grain
title: "FIXED, INCLUDE and EXCLUDE granularity"
description: "Declare an independent grain or add and remove dimensions relative to the current view."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["LOD", "Level of detail", "FIXED", "INCLUDE", "EXCLUDE"]
sources:
  - title: "Tableau · Level of Detail Expressions"
    url: "https://help.tableau.com/current/pro/desktop/en-us/calculations_calculatedfields_lod.htm"
  - title: "Tableau · FIXED Level of Detail Expressions"
    url: "https://help.tableau.com/current/pro/desktop/en-us/calculations_calculatedfields_lod_fixed.htm"
  - title: "Tableau · INCLUDE Level of Detail Expressions"
    url: "https://help.tableau.com/current/pro/desktop/en-us/calculations_calculatedfields_lod_include.htm"
  - title: "Tableau · EXCLUDE Level of Detail Expressions"
    url: "https://help.tableau.com/current/pro/desktop/en-us/calculations_calculatedfields_lod_exclude.htm"
  - title: "Tableau · Filters and Level of Detail Expressions"
    url: "https://help.tableau.com/current/pro/desktop/en-us/calculations_calculatedfields_lod_filters.htm"
  - title: "Tableau · Improve Performance with Context Filters"
    url: "https://help.tableau.com/current/pro/desktop/en-us/filtering_context.htm"
---

# FIXED, INCLUDE and EXCLUDE granularity

For a view grouped by `[Group]` and `[Period]`, the dimensions inside braces decide where the inner aggregation runs.

1. Use **Analysis → Create Calculated Field**. `{ FIXED [Group] : SUM([Value]) }` computes one total per group even when the period changes across marks.

2. `{ INCLUDE [Key] : SUM([Value]) }` adds key to group and period. Set the pill to **Average** to average the key-level totals in each visible cell.

![FIXED · INCLUDE · EXCLUDE](./assets/controls.svg)

3. `{ EXCLUDE [Period] : SUM([Value]) }` removes period while retaining the other view dimensions. Adding another dimension changes this result but leaves the declared FIXED grain intact.

4. Ordinary dimension filters run after FIXED and before INCLUDE and EXCLUDE. To narrow the FIXED population use **Add to Context** on the filter.
