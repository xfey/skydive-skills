---
name: power-bi-mobile-layout
title: "Mobile layout and independent format overrides"
description: "Arrange existing visuals on a phone canvas and detach individual style properties."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Mobile layout", "Page visuals", "Formatting"]
sources:
  - title: "Mobile layout view in Power BI | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/power-bi-create-mobile-optimized-report-mobile-layout-view"
  - title: "Optimize visual formatting | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/power-bi-create-mobile-optimized-report-format-visuals"
---

# Mobile layout and independent format overrides

A report page can have a second layout for portrait viewing. Both layouts share visual definitions.

1. Choose **View → Mobile layout** on the target page. The phone canvas and **Page visuals** list replace the desktop arrangement.

2. Drag existing visuals onto the grid or start with automatic layout. Resize cards with their handles and stack charts in reading order.

![Same visuals, two layouts](./assets/controls.svg)

3. Select a chart in the mobile canvas to adjust text size or legend placement. Changing one setting disconnects just that setting from the desktop format.

4. Discard a mobile override to inherit the current desktop value again. Linked properties continue to follow desktop edits.

5. Removing an item from the mobile canvas leaves the original desktop visual available. Repeat layout choices per page.
