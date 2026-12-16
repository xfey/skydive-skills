---
name: tableau-box-plot
title: "Box plots, whisker rules and underlying marks"
description: "Set the observation grain, compare quartiles and choose between Tukey whiskers and full extent."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Box plot", "IQR", "Outliers"]
sources:
  - title: "Tableau · Build a Box Plot"
    url: "https://help.tableau.com/current/pro/desktop/en-us/buildexamples_boxplot.htm"
  - title: "Tableau · Add Reference Lines, Bands, Distributions, and Boxes"
    url: "https://help.tableau.com/current/pro/desktop/en-us/reference_lines.htm"
  - title: "Tableau · Data Aggregation in Tableau"
    url: "https://help.tableau.com/current/pro/desktop/en-us/calculations_aggregation.htm"
---

# Box plots, whisker rules and underlying marks

The box spans Q1 to Q3 and the line marks the median. The input observations are marks in the view.

1. Put the comparison dimension on **Columns** and a measure on **Rows**. Add a unique observation key to **Detail**, or clear **Analysis → Aggregate Measures** for individual rows.

2. Drag **Box Plot** from **Analytics** to **Cell** to retain the current layout. **Show Me** can build the box plot and rearrange fields.

![Observations · 1.5 × IQR · Full extent](./assets/controls.svg)

3. Edit the box. With the 1.5 IQR rule, whiskers end at the most extreme observations inside `Q1 − 1.5×IQR` and `Q3 + 1.5×IQR`. Points beyond remain outliers.

4. **Maximum extent of the data** extends whiskers to the extremes. **Hide underlying marks (except outliers)** keeps the distribution visible with fewer points.
