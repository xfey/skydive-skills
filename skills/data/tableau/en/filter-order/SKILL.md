---
name: tableau-filter-order
title: "Order of operations and context filters"
description: "Choose which filters change a ranking population, an LOD denominator or only the displayed marks."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Order of operations", "Context", "FIXED", "Top N", "Table calculation"]
sources:
  - title: "Tableau · Tableau's Order of Operations"
    url: "https://help.tableau.com/current/pro/desktop/en-us/order_of_operations.htm"
  - title: "Tableau · Filters and Level of Detail Expressions"
    url: "https://help.tableau.com/current/pro/desktop/en-us/calculations_calculatedfields_lod_filters.htm"
  - title: "Tableau · Improve Performance with Context Filters"
    url: "https://help.tableau.com/current/pro/desktop/en-us/filtering_context.htm"
  - title: "Tableau · Filter Data"
    url: "https://help.tableau.com/current/pro/desktop/en-us/filtering.htm"
---

# Order of operations and context filters

The order of pills on **Filters** does not set execution order. Read the pipeline from top to bottom.

1. Extract filters limit stored rows. Data source filters restrict available data. Right-click a dimension on **Filters → Add to Context** to establish a worksheet subset. The pill turns gray.

2. A regular dimension filter intersects the Top N result without narrowing its candidates. It also leaves `FIXED` and conditional set inputs unchanged. Put the scope filter in context for a local Top N. **Remove from Context** restores the wider pool.

![Extract → Data source · Context · Sets · Condition · Top N · FIXED · Dimension · INCLUDE · EXCLUDE · Measure · Table calculation filter](./assets/controls.svg)

3. Ordinary dimension filters affect `INCLUDE` and `EXCLUDE`. Measure filters then test aggregated results, so an aggregate cutoff cannot remove input rows from an earlier LOD.

4. A table calculation filter such as `INDEX() <= 10` hides marks after calculations. Percent of Total can still include the hidden marks in its denominator.
