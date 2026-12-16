---
name: tableau-dual-axis
title: "Dual axes, independent Marks cards and synchronization"
description: "Overlay bars and lines, control their drawing order and align scales when units agree."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Dual Axis", "Synchronize Axis", "Combo chart"]
sources:
  - title: "Tableau · Use Axes and Multiple Measures in a View"
    url: "https://help.tableau.com/current/pro/desktop/en-us/multiple_measures.htm"
  - title: "Tableau · Build Combination Charts"
    url: "https://help.tableau.com/current/pro/desktop/en-us/qs_combo_charts.htm"
  - title: "Tableau · Edit Axes"
    url: "https://help.tableau.com/current/pro/desktop/en-us/formatting_editaxes.htm"
---

# Dual axes, independent Marks cards and synchronization

Dual axes give two measures the same plotting area while retaining independent encodings.

1. Place a date on **Columns** and two continuous measures on **Rows**. Open the second measure menu and choose **Dual Axis**.

2. On the first **Marks** card choose **Bar**, on the second **Line**. Change **All** only for shared fields. Use **Move Marks to Front** on an axis if its line is covered.

![Separate panes · Dual Axis · Synchronize Axis](./assets/controls.svg)

3. Right-click the secondary axis and select **Synchronize Axis** for compatible measures in the same units. Its range follows the primary axis.

4. Clear **Show Header** on the redundant axis after alignment. With different units keep both axes visible and edit each title via **Edit Axis**.
