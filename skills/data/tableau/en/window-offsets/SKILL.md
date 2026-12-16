---
name: tableau-window-offsets
title: "LOOKUP offsets and moving windows"
description: "Locate a neighbor, sum a bounded frame or average the last three marks in partition order."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["LOOKUP", "WINDOW_SUM", "WINDOW_AVG", "Moving Average"]
sources:
  - title: "Tableau · Table Calculation Functions"
    url: "https://help.tableau.com/current/pro/desktop/en-us/functions_functions_tablecalculation.htm"
  - title: "Tableau · Table Calculation Types"
    url: "https://help.tableau.com/current/pro/desktop/en-us/calculations_tablecalculations_definebasic_runningtotal.htm"
  - title: "Tableau · Quick Table Calculations"
    url: "https://help.tableau.com/current/pro/desktop/en-us/calculations_tablecalculations_quick.htm"
  - title: "Tableau · Show or Hide Missing Values or Empty Rows and Columns"
    url: "https://help.tableau.com/current/pro/desktop/en-us/missing_values.htm"
---

# LOOKUP offsets and moving windows

Offsets count addressed marks. A missing calendar period can make the previous mark more than one period away.

1. Place ascending dates on **Columns**. Choose **Quick Table Calculation → Moving Average**, then **Edit Table Calculation**. Include the current value, two previous and zero next values.

2. The equivalent `WINDOW_AVG(SUM([Value]),-2,0)` uses a partial frame at the start. Use `IF INDEX() >= 3 THEN WINDOW_AVG(SUM([Value]),-2,0) END` to suppress early results.

![LOOKUP · WINDOW_SUM · WINDOW_AVG](./assets/controls.svg)

3. `LOOKUP(SUM([Value]),-1)` returns the preceding aggregate or null beyond a partition edge. `WINDOW_SUM(SUM([Value]),-2,0)` sums the three-mark frame.

4. Set **Compute Using** to the date for each calculation. Use **Show Missing Values** on supported dates to expose gaps before deciding whether nulls should count as zero.
