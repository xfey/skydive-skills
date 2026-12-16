---
name: tableau-filter-scope
title: "Worksheet scope and cascading filter cards"
description: "Share a selection across sheets and constrain a dependent card’s available values."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Apply to Worksheets", "Only Relevant Values", "Filter card"]
sources:
  - title: "Tableau · Apply Filters to Multiple Worksheets"
    url: "https://help.tableau.com/current/pro/desktop/en-us/filtering_global.htm"
  - title: "Tableau · Filter Data"
    url: "https://help.tableau.com/current/pro/desktop/en-us/filtering.htm"
  - title: "Tableau · Filter Data Across Multiple Data Sources"
    url: "https://help.tableau.com/current/pro/desktop/en-us/filter_across_datasources.htm"
---

# Worksheet scope and cascading filter cards

Scope determines which worksheets receive a filter. The card menu controls which choices the viewer sees.

1. Place parent and child dimensions on **Filters**. Choose **Show Filter** for each. On the parent select **Apply to Worksheets → Selected Worksheets** and tick receiving sheets.

2. **All Using This Data Source** shares the selection with sheets using that primary source. **All Using Related Data Sources** requires related fields across sources.

![Parent · Only Relevant Values · Selected sheets](./assets/controls.svg)

3. Open the child card menu and choose **Only Relevant Values**. Its list now reflects the other filters on that sheet. Keep the parent on **All Values in Database** for one-way cascading.

4. Use **All Values in Context** to limit the list only by context filters. Apply the child filter to its own targets separately.
