---
name: power-bi-query-dependencies
title: "Reference, Duplicate and query load settings"
description: "Branch a query and control which results enter the semantic model."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Power Query", "Reference", "Duplicate", "Enable load"]
sources:
  - title: "Using the Queries pane | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-query/queries-pane"
  - title: "Referencing Power Query queries | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/guidance/power-query-referenced-queries"
  - title: "Managing query refresh in Power BI | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/connect-data/refresh-include-in-report-refresh"
---

# Reference, Duplicate and query load settings

A dependent query can reuse preparation steps even if the upstream result has no model table.

1. In Power Query Editor right-click a query → **Reference**. The first step points to the original query's result. Changes upstream flow through.

2. Choose **Duplicate** for an independent copy of the current steps. Existing references inside the copied M code still point to their original targets.

![Change the upstream filter](./assets/controls.svg)

3. Clear **Enable load** on a staging query. Keep it on for the final branches. Disabling load on an existing table removes that table on apply.

4. **Include in report refresh** controls refresh participation for a loaded query. Clearing it keeps the previously loaded table.

5. References share logic. Two loaded branches can each send a request to the source, even with `Table.Buffer` in the parent.
