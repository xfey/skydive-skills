---
name: tableau-waterfall
title: "Waterfall bars from a running total"
description: "Anchor each step at its cumulative endpoint and extend a Gantt bar back to the previous level."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Gantt Bar", "Running Total", "Waterfall"]
sources:
  - title: "Tableau · Build a Gantt Chart"
    url: "https://help.tableau.com/current/pro/desktop/en-us/buildexamples_gantt.htm"
  - title: "Tableau · Quick Table Calculations"
    url: "https://help.tableau.com/current/pro/desktop/en-us/calculations_tablecalculations_quick.htm"
  - title: "Tableau · Table Calculation Functions"
    url: "https://help.tableau.com/current/pro/desktop/en-us/functions_functions_tablecalculation.htm"
  - title: "Tableau · Table Calculations"
    url: "https://help.tableau.com/current/pro/desktop/en-us/calculations_tablecalculations.htm"
  - title: "Tableau · Change the Type of Marks"
    url: "https://help.tableau.com/current/pro/desktop/en-us/viewparts_marks_marktypes.htm"
---

# Waterfall bars from a running total

A waterfall needs one signed change per ordered step. The position and length use opposite signs for the current change.

1. Put the step dimension on **Columns** in sequence and `SUM([Delta])` on **Rows**. Choose **Quick Table Calculation → Running Total**.

2. Set **Compute Using → Table (Across)** for a single row. For grouped steps use **Specific Dimensions** and address only the step.

![Delta · Running Total · Gantt Bar](./assets/controls.svg)

3. Choose **Gantt Bar**. Create `-SUM([Delta])` and drop it on **Size**. An endpoint of 8 after a gain of 3 now reaches back to 5.

4. Place `SUM([Delta]) >= 0` on **Color**. Keep the step order fixed because sorting by magnitude changes every cumulative position.
