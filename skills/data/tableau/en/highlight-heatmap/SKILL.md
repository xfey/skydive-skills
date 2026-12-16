---
name: tableau-highlight-heatmap
title: "Highlight tables, heat maps and treemaps"
description: "Use fixed cells, scaled squares or packed rectangles to separate color from magnitude."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Square", "Heat map", "Treemap"]
sources:
  - title: "Tableau · Build a Highlight Table"
    url: "https://help.tableau.com/current/pro/desktop/en-us/buildexamples_highlight.htm"
  - title: "Tableau · Color Palettes and Effects"
    url: "https://help.tableau.com/current/pro/desktop/en-us/viewparts_marks_markproperties_color.htm"
  - title: "Tableau · Build a Treemap"
    url: "https://help.tableau.com/current/pro/desktop/en-us/buildexamples_treemap.htm"
---

# Highlight tables, heat maps and treemaps

Headers preserve matrix positions. A treemap allocates the available area among marks.

1. Place discrete dimensions on **Rows** and **Columns**. Choose **Square**, drag a measure to **Color** and increase **Size** until cells fill for a highlight table.

2. Copy the measure to **Label** for exact values. For signed data use **Color → Edit Colors** with a diverging palette centered on zero.

![Highlight table · Heat map · Treemap](./assets/controls.svg)

3. For a heat map drop a second, nonnegative measure on **Size**. Empty space within each cell now conveys relative magnitude.

4. For a treemap select dimensions and a measure in **Show Me**. Put grouping fields on **Detail**, magnitude on **Size** and a separate rate on **Color**.
