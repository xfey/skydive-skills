---
name: tableau-totals
title: "Grand totals, subtotals and two-pass aggregation"
description: "Choose total direction and distinguish recalculation on underlying rows from aggregation of visible cells."
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: en
os: [macos, windows]
tags: ["Totals", "Subtotals", "Total Using"]
sources:
  - title: "Tableau · Show Totals"
    url: "https://help.tableau.com/current/pro/desktop/en-us/calculations_totals_grandtotal_turnon.htm"
  - title: "Tableau · Apply Advanced Analysis to the View (Analytics Pane)"
    url: "https://help.tableau.com/current/pro/desktop/en-us/environ_workspace_analytics_pane.htm"
---

# Grand totals, subtotals and two-pass aggregation

An average across all source records can differ from the average of group averages when group sizes differ.

1. In a crosstab drag **Totals** from **Analytics** onto **Row Grand Totals** for a totals column or **Column Grand Totals** for a totals row.

2. Drop on **Subtotals** for nested dimensions. Under **Analysis → Totals** move row totals left or column totals to the top.

![Group means · Automatic · Total Using](./assets/controls.svg)

3. With **Automatic**, Tableau evaluates the measure again at total grain. For three rows averaging 4 and one row at 8, the overall average is 5.

4. Right-click the measure and choose **Total Using → Average** for the unweighted result 6. Use **Total All Using** for supported measures together. Table calculations allow only automatic totals.
