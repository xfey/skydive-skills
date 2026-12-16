---
name: power-bi-model-layouts
title: "Model diagrams, layouts and bulk properties"
description: "Isolate a connected set of tables and edit common properties together."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Model view", "Layouts", "Model explorer"]
sources:
  - title: "Work with Modeling view in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-modeling-view"
  - title: "Work with Model explorer | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/model-explorer"
  - title: "Keyboard shortcuts in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-accessibility-keyboard-shortcuts"
---

# Model diagrams, layouts and bulk properties

Layouts are alternate diagrams of one semantic model. A relationship change affects every layout.

1. Open **Model view** on the left. **All tables** shows the full diagram. Select **+** beside the layout tabs for an empty diagram.

2. Drag a fact table from **Data**, right-click its card and choose **Add related tables**. Arrange lookup cards around the fact.

![Build a focused layout](./assets/controls.svg)

3. Use `Ctrl+Alt+R` on a focused card to reach its relationship lines. Move between lines with `Tab` and follow a line with `Ctrl+Alt+R`.

4. `Ctrl`-select several columns and edit common settings in **Properties**. Hiding keys removes them from report field choices while preserving joins.

5. Switch the **Data** pane to **Model** for **Model explorer**. Expand relationships or measures to find objects independent of card placement.
