---
name: tableau-export-data
title: "Crosstab export, view data and source CSV"
description: "Choose between a formatted matrix, the data supporting a view and all rows in a data source."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Crosstab", "CSV", "View Data", "Excel"]
sources:
  - title: "Tableau · Export Data"
    url: "https://help.tableau.com/current/pro/desktop/en-us/save_export_data.htm"
  - title: "Tableau · View Underlying Data"
    url: "https://help.tableau.com/current/pro/desktop/en-us/inspectdata_viewdata.htm"
  - title: "Tableau · Data Aggregation in Tableau"
    url: "https://help.tableau.com/current/pro/desktop/en-us/calculations_aggregation.htm"
---

# Crosstab export, view data and source CSV

The export command determines whether headings and aggregation are preserved and which rows are available.

1. Use **Worksheet → Export → Crosstab to Excel** for the current row and column structure. On Mac save the file and open it in Excel. On Windows Tableau opens Excel directly.

2. For clipboard output use **Worksheet → Copy → Crosstab**. A measure appears at the displayed grain. Add finer dimensions or clear **Analysis → Aggregate Measures** for finer detail.

![Crosstab · View Data · Source CSV](./assets/controls.svg)

3. **Worksheet → Export → Data** writes the data used by the view to CSV on Mac or an Access database on Windows. For mark-level inspection select marks and open **View Data**.

4. For source-wide CSV on either platform open the **Data Source** page and choose **Data → Export Data to CSV**. Worksheet-only filters and crosstab layout do not define this file.
