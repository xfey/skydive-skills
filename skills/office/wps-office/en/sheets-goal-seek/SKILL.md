---
name: wps-office-sheets-goal-seek
title: "Goal Seek and the changing cell"
description: "Find one input that yields a specified formula result."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Spreadsheets", "Goal Seek", "Formula", "Target", "Input"]
sources:
  - title: "WPS Sheets Goal Seek Guide for Mac"
    url: "https://help.wps.com/c/wps-sheets-import-analysis/2120362310659555329-wps-sheets-goal-seek-guide-for-mac"
  - title: "WPS Sheets Goal Seek User Guide"
    url: "https://help.wps.com/c/wps-sheets-import-analysis/2104459972909322242-wps-sheets-goal-seek-user-guide"
---

# Goal Seek and the changing cell

On Mac or Windows open `Data > What-If Analysis > Goal Seek` in Spreadsheets. The calculation must connect one numeric input to one formula result.

1. For **Set cell** select the formula, for example B2 containing `=A2*1.2`. Enter 120 in **To value**.

2. For **By changing cell** select A2, a numeric input that WPS may replace. Here the implied value is 100.

![Formula · Target · Input](./assets/sheets-goal-seek.svg)

3. Run the calculation. Compare the returned result with the target in the status dialog. Accept to keep the new input or cancel to restore it.

4. For a nonlinear expression the initial value may select a different root. Use Solver when multiple inputs or bounds are required.
