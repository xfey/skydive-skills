---
name: power-bi-dax-query-view
title: "DAX query view and query-scoped measures"
description: "Run table expressions and promote selected measure definitions to an editable model."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["DAX query view", "EVALUATE", "DEFINE MEASURE", "Quick queries"]
sources:
  - title: "Work with DAX query view | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/dax-query-view"
  - title: "Use Performance Analyzer to examine report performance | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/performance-analyzer"
---

# DAX query view and query-scoped measures

A query returns a result grid. Running it alone leaves model definitions unchanged.

1. Open **DAX query view** on the left. Right-click a measure in **Data → Quick queries → Define and evaluate** to generate and run an editable query.

2. Use `EVALUATE TOPN(10, VALUES(Fact[Key]), Fact[Key], ASC)` for a table. Wrap a scalar in a table constructor such as `EVALUATE { COUNTROWS(Fact) }`.

![Query scope and persistence](./assets/controls.svg)

3. Try `DEFINE MEASURE Fact[N] = COUNTROWS(Fact) EVALUATE { [N] }`. The local definition shadows a same-named model measure for this query.

4. **Run** executes the selection or the full script. Include the `DEFINE` block when selecting lines that depend on it. `Ctrl+Alt+P` opens the command palette.

5. Use **Update model** above one definition or **Update model with changes** for all definitions. A live connection limits model editing.
