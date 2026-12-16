---
name: excel-trace-evaluate-formula
title: "Formula Auditing with Trace Precedents and Evaluate Formula"
description: "Follow dependency arrows and step through nested expressions to inspect a logical test."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [Formula Auditing, Trace Precedents, Evaluate Formula]
sources:
  - title: "Display the relationships between formulas and cells | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/display-the-relationships-between-formulas-and-cells"
  - title: "Evaluate a nested formula one step at a time | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/evaluate-a-nested-formula-one-step-at-a-time"
  - title: "Formula Auditing in Excel - Complete Tutorial"
    url: "https://www.excel-easy.com/examples/formula-auditing.html"
---

# Formula Auditing with Trace Precedents and Evaluate Formula

**Trace Precedents** displays inputs. **Evaluate Formula** shows the order of calculation. To inspect a boundary test, use A2 = 5, B2 = 20, C2 `=A2*B2` and D2 `=IF(C2>100,C2*90%,C2)`.

1. Select D2 and choose `Formulas > Trace Precedents` twice. The first arrows identify C2. The next level reveals A2 and B2.

2. With D2 selected choose `Formulas > Evaluate Formula`. Click **Evaluate** until the comparison reads `100>100`.
3. The test returns FALSE, so IF selects C2. To inspect the multiplication, restart and use **Step In** on the first underlined C2, then **Step Out**.

![The threshold comparison changes the branch](./assets/trace-evaluate-formula.svg)

4. Change the comparison in D2 to `C2>=100`. The result becomes 90. If Evaluate Formula is unavailable on Mac, put `=C2>=100` in a spare cell to inspect the test.

5. Select C2 and choose `Formulas > Trace Dependents` to see which totals rely on it. Finish with **Remove Arrows**.
