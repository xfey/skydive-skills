---
name: tableau-show-me-scatter
title: "Show Me, scatter plots and mark granularity"
description: "Use selection requirements to build a scatter plot and switch between aggregate, member and row marks."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Show Me", "Scatter plot", "Aggregate Measures"]
sources:
  - title: "Tableau · Use Show Me to Start a View"
    url: "https://help.tableau.com/current/pro/desktop/en-us/buildauto_showme.htm"
  - title: "Tableau · Build a Scatter Plot"
    url: "https://help.tableau.com/current/pro/desktop/en-us/buildexamples_scatter.htm"
  - title: "Tableau · Keyboard Shortcuts"
    url: "https://help.tableau.com/current/pro/desktop/en-us/shortcut.htm"
  - title: "Tableau · Data Aggregation in Tableau"
    url: "https://help.tableau.com/current/pro/desktop/en-us/calculations_aggregation.htm"
---

# Show Me, scatter plots and mark granularity

A scatter plot positions each mark by two continuous measures. A single point often represents two grand aggregates.

1. Select two measures with `⌘+Click` (Windows `Ctrl+Click`). Open **Show Me** with `⌘1` (Windows `Ctrl+1`). Hover a chart to see required field types.

2. Choose the scatter plot. **Columns** sets X and **Rows** sets Y. Use `⌃⌘W` (Windows `Ctrl+W`) to exchange them.

![Aggregate · Detail · Disaggregate](./assets/controls.svg)

3. Place an identifier on **Detail** for one mark per member. A further dimension on **Color** splits a member if it spans several categories.

4. For individual records clear **Analysis → Aggregate Measures**. Reduce opacity under **Color** to reveal coincident points. Re-enable aggregation for grouped comparisons.
