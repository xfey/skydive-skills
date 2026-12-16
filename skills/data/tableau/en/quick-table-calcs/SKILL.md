---
name: tableau-quick-table-calcs
title: "Quick table calculations and secondary comparisons"
description: "Transform a measure in place and compare cumulative values with a second table calculation."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Running Total", "Percent of Total", "Difference"]
sources:
  - title: "Tableau · Quick Table Calculations"
    url: "https://help.tableau.com/current/pro/desktop/en-us/calculations_tablecalculations_quick.htm"
  - title: "Tableau · Table Calculation Types"
    url: "https://help.tableau.com/current/pro/desktop/en-us/calculations_tablecalculations_definebasic_runningtotal.htm"
  - title: "Tableau · Table Calculations"
    url: "https://help.tableau.com/current/pro/desktop/en-us/calculations_tablecalculations.htm"
---

# Quick table calculations and secondary comparisons

Quick calculations transform the aggregate values in the view. A triangle on the pill marks a table calculation.

1. Copy the measure using `⌘+Drag` (Windows `Ctrl+Drag`) to retain the original. On the copy choose **Quick Table Calculation → Running Total**.

2. Open **Edit Table Calculation**. Select Sum and **Compute Using → Table (Across)** for a chronological row. Changing the sort also changes the accumulation order.

![Input · Running Total · Difference](./assets/controls.svg)

3. Choose **Difference** and set **Relative to** Previous or First for a baseline comparison. **Percent of Total** divides each value by the partition total.

4. For change in the running sum keep **Running Total**, enable **Add Secondary Calculation** and choose **Percent Difference** relative to the previous result. **Clear Table Calculation** restores the underlying aggregate.
