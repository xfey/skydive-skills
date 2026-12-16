---
name: power-bi-filter-scopes
title: "Filter scopes, locks and hidden cards"
description: "Apply report, page and visual constraints while controlling which cards readers can change."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Filters pane", "Visual filters", "Page filters", "Lock filter"]
sources:
  - title: "Add a filter to a report in Power BI | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/power-bi-report-add-filter"
  - title: "Format filters in Power BI reports | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/power-bi-report-filter"
---

# Filter scopes, locks and hidden cards

Filters at different scopes apply together. An unrestricted visual still inherits page and report filters.

1. Open **View → Filters**. Select a chart and drag a field to **Filters on this visual**. The field can be absent from the chart itself.

2. Use **Filters on this page** to affect every visual here. Use **Filters on all pages** to apply the condition across the report.

![Which visuals receive each filter](./assets/controls.svg)

3. Choose **Basic filtering** for a value list or **Advanced filtering** for conditions. Apply a measure threshold at visual scope to filter aggregated groups.

4. On a filter card choose **Lock filter** to keep its condition visible but fixed. **Hide filter** removes the card from reading view while keeping its effect.

5. To diagnose missing rows, inspect all three levels and slicers. Clearing one card leaves the other constraints in place.
