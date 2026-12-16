---
name: tableau-date-levels
title: "Date parts, truncated dates and missing periods"
description: "Pool periods across years or keep a chronological series and expose gaps along its axis."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Date part", "Date value", "DATEPART", "DATETRUNC"]
sources:
  - title: "Tableau · Change Date Levels"
    url: "https://help.tableau.com/current/pro/desktop/en-us/dates_levels.htm"
  - title: "Tableau · Continuous Dates"
    url: "https://help.tableau.com/current/pro/desktop/en-us/dates_continuous.htm"
  - title: "Tableau · Date Functions"
    url: "https://help.tableau.com/current/pro/desktop/en-us/functions_functions_date.htm"
  - title: "Tableau · Show or Hide Missing Values or Empty Rows and Columns"
    url: "https://help.tableau.com/current/pro/desktop/en-us/missing_values.htm"
---

# Date parts, truncated dates and missing periods

The two Month choices on a date pill answer different questions even when they share the same label.

1. Drag a date to **Columns**. Select **Month** in the upper date-part group to combine equal month numbers across years. `DATEPART('month',[Date])` returns 1–12.

2. Choose **Month** in the lower date-value group to preserve the year. `DATETRUNC('month',[Date])` returns the start of that month. **Exact Date** keeps source precision.

![Date part · Date value · Exact Date](./assets/controls.svg)

3. Switch a truncated date to **Discrete** for separate year-month headers or **Continuous** for elapsed-time spacing. Switching color alone need not change the date level.

4. Use **Show Missing Values** on a date header or axis when Tableau can infer the range. `ZN` replaces existing null values but cannot create absent records.
