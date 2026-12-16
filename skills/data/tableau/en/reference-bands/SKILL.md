---
name: tableau-reference-bands
title: "Reference lines, parameter bands and distributions"
description: "Scope benchmarks to the table, pane or cell and bind thresholds to parameter controls."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Analytics", "Constant Line", "Average Line", "Reference Band", "Distribution Band"]
sources:
  - title: "Tableau · Apply Advanced Analysis to the View (Analytics Pane)"
    url: "https://help.tableau.com/current/pro/desktop/en-us/environ_workspace_analytics_pane.htm"
  - title: "Tableau · Add Reference Lines, Bands, Distributions, and Boxes"
    url: "https://help.tableau.com/current/pro/desktop/en-us/reference_lines.htm"
  - title: "Tableau · Create Parameters"
    url: "https://help.tableau.com/current/pro/desktop/en-us/parameters_create.htm"
---

# Reference lines, parameter bands and distributions

The drop target sets where Tableau recomputes the benchmark along a continuous axis.

1. Open **Analytics** beside **Data**. Drag **Constant Line** for a literal value or **Average Line** for the mean of marks. Drop on **Table**, **Pane** or **Cell** where offered.

2. Drag **Reference Line**. Set **Value** to a compatible parameter, choose a label and use **Show Parameter** to move the line. A field used as a benchmark can be placed on **Detail**.

![Reference Line · Reference Band · Distribution](./assets/controls.svg)

3. For **Reference Band**, choose separate lower and upper parameters in **Value (From)** and **Value (To)**. Set the fill between them.

4. For a **Distribution Band**, choose percentages of a reference value, percentiles, quantiles or standard deviations. A confidence interval can use a numeric parameter for its level. Click the band’s outer edge to edit it.
