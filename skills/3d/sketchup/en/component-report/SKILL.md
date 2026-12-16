---
name: sketchup-component-report
title: "Generate Report grouping and quantities"
description: "Choose a nesting level, aggregate component data and separate a CSV from its reusable template."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Generate Report", "Group By", "Quantity", "CSV"]
sources:
  - title: "SketchUp · Generating an Attribute Report"
    url: "https://help.sketchup.com/en/sketchup/generating-attribute-report"
  - title: "SketchUp · Using SketchUp’s Generate Report Service"
    url: "https://help.sketchup.com/en/sketchup/generate-report"
  - title: "SketchUp · Inspecting an Entity"
    url: "https://help.sketchup.com/en/sketchup/inspecting-entity"
---

# Generate Report grouping and quantities

**File → Generate Report → Create New Template** opens report settings. Choose the entire model or the current selection. Preselect a branch before opening the report for a partial schedule.

- **Component Nesting Levels** starts at 1 for the root model. Use `2` for top-level objects or `2-4,6` for a range plus another level. Inspect **Outliner** to locate repeated subcomponents.

- In **Format Columns** put **Definition Name** under **Group By** and **Quantity** in report attributes. All instances sharing a definition now contribute to one row.

![Level 2  ·  four instances · Group by definition](./assets/controls.svg)

- Add a differentiating attribute such as material or dimension to Group By to split variants. Grouping by a unique instance name can turn each instance into a separate row.

- For numeric columns choose aggregation and units deliberately. A subtotal uses quantity times value. Avoid including parent and child volumes in the same total when they represent the same parts.

- **Run** previews rows. **Download** writes CSV data. **Save to Model** keeps settings in the SKP, while **Export** saves a `.grt` report template to import into another model.
