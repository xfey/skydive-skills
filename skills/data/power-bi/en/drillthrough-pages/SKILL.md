---
name: power-bi-drillthrough-pages
title: "Drillthrough filters, extra context and Back"
description: "Pass a selected key to a detail page and choose which surrounding filters travel with it."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Drillthrough", "Keep all filters", "Back button"]
sources:
  - title: "Drillthrough in Power BI reports: Navigate to detailed insights | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-drillthrough"
  - title: "Use report page drillthrough | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/guidance/report-drillthrough"
  - title: "Create and configure buttons in Power BI reports | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-buttons"
  - title: "Add a filter to a report in Power BI | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/power-bi-report-add-filter"
---

# Drillthrough filters, extra context and Back

Drillthrough navigates to another page. Drilling down changes the hierarchy level within a visual.

1. On a new detail page select blank canvas. Drag the key from **Data** into **Drillthrough** under **Visualizations**. Power BI adds a **Back** button.

2. Add detail visuals reachable from that key through relationships. Use the same model field on the source visual at the matching grain.

![Context passed to the detail page](./assets/controls.svg)

3. With **Keep all filters** enabled, additional source context such as year travels with the key. Disable it to pass only configured drillthrough fields. Target filters still apply.

4. On the source page right-click a data point → **Drillthrough** → destination. If absent, check field identity and whether aggregation removed the key.

5. For a button enable **Action → Drillthrough** and specify the destination. Select a compatible point before `Ctrl`-clicking in Desktop. Use **Back** to return.
