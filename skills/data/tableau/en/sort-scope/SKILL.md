---
name: tableau-sort-scope
title: "Nested, field and manual sorting"
description: "Rank members separately in each pane, enforce one global order or arrange headers by hand."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Nested sort", "Field sort", "Manual sort"]
sources:
  - title: "Tableau · Sort Data"
    url: "https://help.tableau.com/current/pro/desktop/en-us/sortgroup_sorting_computed_howto.htm"
  - title: "Tableau · Edit Default Settings and Properties for Fields"
    url: "https://help.tableau.com/current/pro/desktop/en-us/datafields_fieldproperties.htm"
---

# Nested, field and manual sorting

With two nested dimensions the same member may need a different position under each parent.

1. Place parent then child on **Rows** and a measure on **Columns**. Click the axis sort icon for a nested sort. Click again to reverse, then again to clear.

2. In the inner pill’s **Sort** dialog set **Sort By → Nested**. Select the comparison field and aggregation to rank within each parent.

![Nested · Field · Manual](./assets/controls.svg)

3. Choose **Field** for a single order based on aggregated values across panes. **Alphabetic** orders member labels independently of the measure.

4. Choose **Manual** to rearrange the list or drag headers in the view. **Clear Sort** removes the local order. Use **Default Properties → Sort** for future placements.
