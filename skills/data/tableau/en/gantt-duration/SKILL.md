---
name: tableau-gantt-duration
title: "Gantt start dates and duration units"
description: "Anchor interval bars on continuous dates and size them with day or fractional-day calculations."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Gantt Bar", "DATEDIFF", "Size"]
sources:
  - title: "Tableau · Build a Gantt Chart"
    url: "https://help.tableau.com/current/pro/desktop/en-us/buildexamples_gantt.htm"
  - title: "Tableau · Date Functions"
    url: "https://help.tableau.com/current/pro/desktop/en-us/functions_functions_date.htm"
  - title: "Tableau · Change the Type of Marks"
    url: "https://help.tableau.com/current/pro/desktop/en-us/viewparts_marks_marktypes.htm"
  - title: "Tableau · Change Date Levels"
    url: "https://help.tableau.com/current/pro/desktop/en-us/dates_levels.htm"
---

# Gantt start dates and duration units

The axis supplies the start coordinate. A Gantt bar extends by the signed value on **Size**.

1. Put an interval identifier on **Rows** and the start field on **Columns**. Choose **Exact Date → Continuous** and set the mark type to **Gantt Bar**.

2. Choose **Analysis → Create Calculated Field**. For whole calendar days use `DATEDIFF('day',[Start],[End])` and place it on **Size**.

![Start · Size · Detail](./assets/controls.svg)

3. For timestamps use `DATEDIFF('minute',[Start],[End])/1440.0`. A six-hour span then occupies 0.25 days on the date axis.

4. Put a unique interval key on **Detail** when a row contains several spans. Summing duplicate durations lengthens the bar. Negative values extend left.
