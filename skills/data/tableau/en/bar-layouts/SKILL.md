---
name: tableau-bar-layouts
title: "Stacked, side-by-side and overlaid bars"
description: "Move the grouping dimension between Color and a shelf to change the comparison baseline."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Stack Marks", "Bar", "Color"]
sources:
  - title: "Tableau · Build a Bar Chart"
    url: "https://help.tableau.com/current/pro/desktop/en-us/buildexamples_bar.htm"
  - title: "Tableau · Stack Marks"
    url: "https://help.tableau.com/current/pro/desktop/en-us/viewparts_marks_stacking.htm"
  - title: "Tableau · Control the Appearance of Marks"
    url: "https://help.tableau.com/current/pro/desktop/en-us/viewparts_marks_markproperties.htm"
---

# Stacked, side-by-side and overlaid bars

A stack shows contributions to a total. Adjacent bars give every subgroup its own zero baseline.

1. Put a discrete category on **Columns**, a continuous measure on **Rows** and choose **Bar**. Place the subgroup on **Color**.

2. Choose **Analysis → Stack Marks → On**. Positive and negative segments accumulate on opposite sides of zero.

![Stacked · Side by side · Stack Marks off](./assets/controls.svg)

3. For side-by-side bars copy the subgroup from **Color** to the right of the category on **Columns** with `⌘+Drag` (Windows `Ctrl+Drag`).

4. Remove the subgroup from **Columns** and set stacking to **Off** for overlapping marks at the same position. Use opacity to expose covered bars. **Automatic** restores type-dependent stacking.
