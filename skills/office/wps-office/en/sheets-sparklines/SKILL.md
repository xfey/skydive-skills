---
name: wps-office-sheets-sparklines
title: "Sparkline ranges and sign displays"
description: "Fit one data series per cell and fill adjacent rows with their own trends."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Spreadsheets", "Sparklines", "Data", "Column", "Win/Loss"]
sources:
  - title: "WPS Sheets Sparklines Feature User Guide"
    url: "https://help.wps.com/c/wps-slides-editing-collaboration/2118183496525066241-wps-sheets-sparklines-feature-user-guide"
  - title: "WPS表格迷你图功能使用指南"
    url: "https://help.wps.cn/c/et-bjyxz/2118183496525066241"
---

# Sparkline ranges and sign displays

In Spreadsheets select H2 and choose `Insert > Sparklines > Line`. Use an XLSX workbook if the command is unavailable in legacy XLS format.

1. In **Create Sparklines** set B2:E2 as data and H2 as the location. Source order determines the plotted sequence.

2. Line emphasizes direction. Column compares magnitudes. Win/Loss shows the sign and gives positive results the same height regardless of size.

![Data · Column · Win/Loss](./assets/sheets-sparklines.svg)

3. Drag H2’s lower-right fill handle down. H3 uses B3:E3. Widen the output column to separate crowded points.

4. Select the sparkline to reveal **Sparkline Tools** for changing its type or clearing the graphic. The source numbers remain separate.
