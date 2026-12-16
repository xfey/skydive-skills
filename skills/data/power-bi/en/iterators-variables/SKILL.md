---
name: power-bi-iterators-variables
title: "SUMX, AVERAGEX, RANKX and VAR debugging"
description: "Set the iteration grain, choose tie behavior and inspect intermediate DAX results."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["DAX", "SUMX", "AVERAGEX", "RANKX", "VAR"]
sources:
  - title: "RANKX | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/dax/rankx-function-dax"
  - title: "Use variables to improve your DAX formulas | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/dax/best-practices/dax-variables"
  - title: "Learn DAX basics in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-quickstart-learn-dax-basics"
  - title: "Keyboard shortcuts in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-accessibility-keyboard-shortcuts"
---

# SUMX, AVERAGEX, RANKX and VAR debugging

An iterator evaluates its expression for each row of its first argument. The input table defines the unit of comparison.

1. Use **Modeling → New measure**. `Total = SUMX(Fact, Fact[Qty] * Fact[Rate])` multiplies per row before adding.

2. `AVERAGEX(VALUES(Dim[Key]), [Total])` weights each nonblank key result equally. Averaging fact rows gives frequent keys greater weight.

![Descending rank after a tie](./assets/controls.svg)

3. On key rows use `RANKX(ALLSELECTED(Dim[Key]), [Total], , DESC, DENSE)`. After a tie at first place, `DENSE` returns 2 and `SKIP` returns 3 for the next of three rows.

4. Write `VAR Pool = ALLSELECTED(Dim[Key]) RETURN COUNTROWS(Pool)` to inspect the comparison set. Then replace the return expression with the rank using `Pool`.

5. `Ctrl+J` expands the DAX bar. Keep `[Total]` inside the iterator. A scalar variable evaluated outside holds one fixed value across all candidates.
