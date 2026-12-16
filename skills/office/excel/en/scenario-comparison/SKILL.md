---
name: excel-scenario-comparison
title: "Scenario Manager input sets and summary reports"
description: "Store multiple input sets, switch the active values and compare result cells in a static summary."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [windows]
tags: [Scenario Manager, What-If Analysis, Scenario Summary]
sources:
  - title: "Switch between various sets of values by using scenarios | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/switch-between-various-sets-of-values-by-using-scenarios"
  - title: "What-If Analysis in Excel - Complete Tutorial"
    url: "https://www.excel-easy.com/data-analysis/what-if-analysis.html"
---

# Scenario Manager input sets and summary reports

In Excel for Windows each scenario stores up to 32 changing cells. Result cells hold dependent formulas. For example, set B2:B4 to 30, 18, 100 and B5 to `=(B2-B3)*B4-500`.

1. Use the **Name Box** to name B2:B5 individually **InputX**, **InputY**, **InputZ**, **OutputVal**. These names label the report.

2. Select B2:B4. Choose `Data > What-If Analysis > Scenario Manager > Add`. Name the case **Base** and keep the current values.
3. Add **Low** (28, 19, 80) and **High** (32, 18, 120) using the same **Changing cells**. Enter values in cell order.

![Three input cells change together](./assets/scenario-comparison.svg)

4. Select a case and click **Show** to write its inputs to B2:B4. Show Base again before reporting.

5. Choose **Summary > Scenario summary** and set **Result cells** to B5. Regenerate the summary after editing a scenario. The report is a snapshot.
