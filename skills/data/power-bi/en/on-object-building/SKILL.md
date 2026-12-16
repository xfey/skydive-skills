---
name: power-bi-on-object-building
title: "On-object interaction and field wells"
description: "Switch from automatic visual suggestions to explicit axis, legend and value assignments."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["On-object interaction", "Visualizations", "Field wells"]
sources:
  - title: "Use on-object interaction with visuals in your report (preview) | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/power-bi-on-object-interaction"
  - title: "Get started with Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/fundamentals/desktop-getting-started"
  - title: "Keyboard shortcuts in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-accessibility-keyboard-shortcuts"
---

# On-object interaction and field wells

On-object interaction moves build and format controls onto the selected visual.

1. Where optional, enable **File → Options and settings → Options → Preview features → On-object interaction** and restart Desktop.

2. Insert a chart from the ribbon or drag fields from **Data** to a blank canvas. In the pane layout choose the chart under **Visualizations**.

![Column chart field assignments](./assets/controls.svg)

3. Use **Build a visual → Add data**. Turn off **Suggest a type** to expose field wells and keep the chosen chart type while adding fields.

4. For a column chart put a category on the X-axis, a measure on the Y-axis and a series field in **Legend**. Move a field between wells to change its role.

5. Double-click the visual to enter format mode. Select a subelement or double-click its title to edit text. `Enter` accepts the edit.
