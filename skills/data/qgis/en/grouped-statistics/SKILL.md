---
name: qgis-grouped-statistics
title: "Statistics by categories and geometry aggregation"
description: "Produce a grouped statistics table or build features with expressions for every output field."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Input rows", "Statistics by categories", "Aggregate", "Field(s) with categories", "Dissolve"]
sources:
  - title: "QGIS 3.44 · Vector analysis"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/processing_algs/qgis/vectoranalysis.html#statistics-by-categories"
  - title: "QGIS 3.44 · Vector geometry"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/processing_algs/qgis/vectorgeometry.html#aggregate"
---

# Statistics by categories and geometry aggregation

A category key may contain several columns. Each distinct combination defines one result group.

1. Search **Processing → Toolbox → Statistics by categories**. Set **Field(s) with categories** and choose a numeric field to summarize. Leave the value field empty for counts alone.

2. Numeric fields yield measures including sum and mean. Text fields offer different summaries such as length statistics. The result is a table keyed by category.

![Group rows by a key](./assets/controls.svg)

3. For spatial output open **Aggregate** and group by `"class"` or an expression. Use `NULL` as the grouping expression to collect all features in one group.

4. In the field mapping retain the key with `first_value`, total a numeric column with `sum` and assign output types. Collected pieces can remain separate inside multipart geometry. Use **Dissolve** to remove seams.
