---
name: power-bi-applied-steps-folding
title: "Applied Steps and the query folding boundary"
description: "Trace which transformations Power Query delegates to the source."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Power Query", "Applied Steps", "Query folding", "View Native Query"]
sources:
  - title: "Query overview in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-query-overview"
  - title: "Using the Applied Steps list | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-query/applied-steps"
  - title: "Query folding examples | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-query/query-folding-examples"
  - title: "Query folding guidance in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/guidance/power-query-folding"
---

# Applied Steps and the query folding boundary

Each step previews the result up to that point. Folding combines supported operations into a source request.

1. Open **Home → Transform data** and select a query. In **Query Settings → Applied Steps**, select consecutive steps to compare schema and values.

2. Use the gear to reopen settings where available. Deleting or reordering a rename can break later references to its output column.

![Partial folding](./assets/controls.svg)

3. On a supported SQL connection, right-click a step → **View Native Query**. Look for projected columns and the filter in the generated SQL.

4. If the command becomes unavailable, work backward to the last working step. Some connectors never expose native text, so a disabled command alone is inconclusive.

5. Move compatible filters before local transforms when results are equivalent. Import can finish locally, while DirectQuery tables require folding.
