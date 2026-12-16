---
name: tableau-field-roles
title: "Dimensions, measures and blue or green pills"
description: "Choose grouping or aggregation independently from the header or axis a field draws."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Discrete", "Continuous", "Drop Field", "Aggregation"]
sources:
  - title: "Tableau · Field Types: Dimensions and Measures, Blue and Green"
    url: "https://help.tableau.com/current/pro/desktop/en-us/datafields_typesandroles.htm"
  - title: "Tableau · Convert Fields Between Discrete and Continuous"
    url: "https://help.tableau.com/current/pro/desktop/en-us/datafields_typesandroles_convertdisctocont.htm"
  - title: "Tableau · Convert a Measure to a Dimension"
    url: "https://help.tableau.com/current/pro/desktop/en-us/datafields_typesandroles_convertdimtomeas.htm"
  - title: "Tableau · Keyboard Shortcuts"
    url: "https://help.tableau.com/current/pro/desktop/en-us/shortcut.htm"
---

# Dimensions, measures and blue or green pills

Dimension and measure describe how a field participates in the query. Pill color describes how its values are displayed.

1. In the **Data** pane, right-click a numeric identifier and choose **Convert to Dimension** to group records by key. A measure normally enters the view as an aggregate such as `SUM`.

2. On **Rows** or **Columns** choose **Discrete** for a blue pill with member headers. Choose **Continuous** for a green pill with a scaled axis.

![Discrete · Continuous](./assets/controls.svg)

3. Use `⌥+Drag` (Windows right-click and drag) from the pane to a shelf for **Drop Field**. Choose the aggregation or date level before placing the field.

4. `⌘+Drag` (Windows `Ctrl+Drag`) copies a pill so the two instances can have different roles. Swap shelves with `⌃⌘W` (Windows `Ctrl+W`).
