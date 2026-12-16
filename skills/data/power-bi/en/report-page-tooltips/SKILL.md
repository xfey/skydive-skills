---
name: power-bi-report-page-tooltips
title: "Report page tooltips and field matching"
description: "Build a compact hover page and control its automatic or explicit assignment."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Report page tooltip", "Tooltip fields", "Hover"]
sources:
  - title: "Create report tooltips in Power BI | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-tooltips"
  - title: "Keyboard shortcuts in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-accessibility-keyboard-shortcuts"
---

# Report page tooltips and field matching

A report tooltip renders a second page in the hovered point's filter context.

1. Create a page with **+**, select blank canvas → **Format → Canvas settings** and choose the **Tooltip** size preset.

2. Under **Page information** name the page and enable **Tooltip**. Check the layout at actual size because fit-to-page magnifies small canvases.

![Hover context](./assets/controls.svg)

3. Add a compact chart or card. Put the matching field in **Tooltip fields** so visuals using that field can discover the page.

4. To override matching select the source visual → **Format → Tooltips → Page** and choose the page. **Auto** restores field matching.

5. Hover a point or use `Ctrl+H` with keyboard focus. Tooltip content cannot be scrolled or selected. Use drillthrough for interactive detail.
