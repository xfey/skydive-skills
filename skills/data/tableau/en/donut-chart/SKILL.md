---
name: tableau-donut-chart
title: "Donut charts with a dual-axis center"
description: "Overlay a smaller solid mark on a segmented pie while keeping the center label at total grain."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Pie", "Dual Axis", "Circle"]
sources:
  - title: "Tableau · Build a Pie Chart"
    url: "https://help.tableau.com/current/pro/desktop/en-us/buildexamples_pie.htm"
  - title: "Tableau · Use Axes and Multiple Measures in a View"
    url: "https://help.tableau.com/current/pro/desktop/en-us/multiple_measures.htm"
  - title: "Tableau · Control the Appearance of Marks"
    url: "https://help.tableau.com/current/pro/desktop/en-us/viewparts_marks_markproperties.htm"
  - title: "Tableau · Edit Axes"
    url: "https://help.tableau.com/current/pro/desktop/en-us/formatting_editaxes.htm"
  - title: "Tableau · Ad-Hoc Calculations"
    url: "https://help.tableau.com/current/pro/desktop/en-us/calculations_calculatedfields_adhoc.htm"
---

# Donut charts with a dual-axis center

Two identical constant axes keep both marks concentric. Only the outer layer should be partitioned into slices.

1. Double-click **Rows**, type `MIN(1)` and press Return. Copy the pill beside itself with `⌘+Drag` (Windows `Ctrl+Drag`).

2. On the first card choose **Pie**. Put a dimension on **Color** and a nonnegative measure on **Angle**. Leave **All** free of the slicing dimension.

![Pie · Circle · Dual Axis](./assets/controls.svg)

3. On the second card choose **Circle**, set its color to the pane background and reduce **Size**. Put the summed measure on **Label** for the total.

4. Choose **Dual Axis** on the second pill and **Synchronize Axis** on the secondary axis. Clear both **Show Header** options and bring the circle forward if obscured.
