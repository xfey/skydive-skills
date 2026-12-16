---
name: power-bi-calculate-context
title: "CALCULATE, context transition and visual totals"
description: "Choose which filters a denominator removes and which selections it retains."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["CALCULATE", "Filter context", "ALLSELECTED", "ALLEXCEPT", "REMOVEFILTERS"]
sources:
  - title: "CALCULATE | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/dax/calculate-function-dax"
  - title: "ALLSELECTED | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/dax/allselected-function-dax"
  - title: "Learn DAX basics in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-quickstart-learn-dax-basics"
  - title: "Create and use parameters to visualize variables in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-what-if"
---

# CALCULATE, context transition and visual totals

`CALCULATE` evaluates an expression under modified filters. The table or column named in the modifier determines its reach.

1. In **Modeling → New measure**, define `N = COUNTROWS(Fact)`. Put `Dim[Group]` on matrix rows with an active dimension-to-fact relationship.

2. `CALCULATE([N], Dim[Group]="A")` replaces an existing filter on that column. Wrap the condition in `KEEPFILTERS` to intersect instead.

![Matrix row A · slicer selects A and B](./assets/controls.svg)

3. `CALCULATE([N], REMOVEFILTERS(Dim[Group]))` clears the group filter. `ALL(Dim[Group])` also works here and can additionally return a table.

4. `ALLEXCEPT(Dim, Dim[Year])` retains the year filter on that table. For share within an outside selection use `DIVIDE([N], CALCULATE([N], ALLSELECTED(Dim[Group])))`.

5. Inside a row iterator, `CALCULATE(COUNTROWS(Fact))` turns row context into filters. Calling `[N]` there performs the transition automatically.
