---
name: power-bi-field-parameters
title: "Field parameters for dynamic axes and measures"
description: "Bind two independent slicers to the grouping and value fields of one visual."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Field parameters", "Dynamic axis", "NAMEOF", "Measure switcher"]
sources:
  - title: "Use field parameters to let report readers change visuals | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/power-bi-field-parameters"
  - title: "Slicers overview in Power BI | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-slicers"
---

# Field parameters for dynamic axes and measures

A field parameter substitutes model field references into a visual. Its labels and order live in a generated table.

1. Open **Modeling → New parameter → Fields**. Name an axis parameter and add dimension columns. Drag entries to reorder them and edit their labels.

2. Add its slicer and drag the parameter to the chart X-axis. Repeat with explicit measures and place this second parameter on the value axis.

![Two independent selectors](./assets/controls.svg)

3. A generated entry such as `("Year", NAMEOF('Date'[Year]), 0)` contains label, field reference and order. Keep all three unique across entries.

4. Single selection gives one field at a time. Multiple dimensions can create a hierarchy. Clearing all choices is equivalent to selecting all fields.

5. Use the underlying fields for drillthrough or tooltip links. A live connection needs a local model before you can create parameters.
