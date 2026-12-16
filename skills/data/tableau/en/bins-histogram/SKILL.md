---
name: tableau-bins-histogram
title: "Numeric bins and histogram counts"
description: "Choose an interval width and count records or distinct keys inside each bin."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Bins", "Histogram", "Count"]
sources:
  - title: "Tableau · Create Bins from a Continuous Measure"
    url: "https://help.tableau.com/current/pro/desktop/en-us/calculations_bins.htm"
  - title: "Tableau · Build a Histogram"
    url: "https://help.tableau.com/current/pro/desktop/en-us/buildexamples_histogram.htm"
  - title: "Tableau · Show or Hide Missing Values or Empty Rows and Columns"
    url: "https://help.tableau.com/current/pro/desktop/en-us/missing_values.htm"
---

# Numeric bins and histogram counts

A bin field groups continuous observations into equal intervals labeled by their lower boundary.

1. In the **Data** pane right-click a numeric field and choose **Create → Bins**. Inspect **Suggest Bin Size** or enter a positive **Size of bins**.

2. A width of 5 places 10 and 14 in the bin beginning at 10. A value of 15 starts the next bin. Drag the bin dimension to **Columns**.

![Width = 5 · Count · Histogram](./assets/controls.svg)

3. Put the original field on **Rows** and change its aggregation to **Count**. For unique entities count distinct keys instead. A key may occur in several bins.

4. Choose **Bar**. Use **Show Missing Values** on the bin header for empty intermediate bins where available. Edit the bin definition to change width across views.
