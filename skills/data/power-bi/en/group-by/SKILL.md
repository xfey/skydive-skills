---
name: power-bi-group-by
title: "Group By with scalar and nested outputs"
description: "Combine counts, totals and retained rows at a chosen key grain."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Power Query", "Group By", "All Rows", "Table.Max"]
sources:
  - title: "Grouping or summarizing rows | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-query/group-by"
  - title: "Use Power Query to transform data | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-query/power-query-ui"
---

# Group By with scalar and nested outputs

Each distinct combination of grouping columns produces one output row.

1. Select a key in Power Query Editor → **Home → Group By**. Use **Advanced** to add another grouping column.

2. Name each output separately. **Count Rows** counts records including those with null values. **Sum** takes a numeric input column.

![One row per key](./assets/controls.svg)

3. Add **All Rows** as `Detail` to keep a table in every group. Click beside a table link to preview the rows below.

4. Use **Add Column → Custom Column** with `Table.Max([Detail], "Value")` to return one record with the largest value per group.

5. Expand that record for companion fields. Expanding the entire nested table instead repeats group totals on every detail row.
