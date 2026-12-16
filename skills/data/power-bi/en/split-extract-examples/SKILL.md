---
name: power-bi-split-extract-examples
title: "Split, extract and infer text transformations"
description: "Choose whether a delimiter creates columns, rows or one derived value."
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: en
os: [windows]
tags: ["Power Query", "Split Column", "Extract", "Column From Examples"]
sources:
  - title: "Split columns by delimiter | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-query/split-columns-delimiter"
  - title: "Add a column from examples in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-add-column-from-example"
  - title: "Query overview in Power BI Desktop | Microsoft Learn"
    url: "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-query-overview"
---

# Split, extract and infer text transformations

Choose the output shape before splitting. Extra rows change the grain of every repeated field.

1. In Power Query Editor select a text column → **Transform → Split Column → By Delimiter**. Supply a separator and choose the leftmost, rightmost or every occurrence.

2. Under **Advanced options** split into columns for fixed parts or rows for variable-length lists. Trim spaces on the output.

![Input  AB-12-X](./assets/controls.svg)

3. Use **Add Column → Extract → Text Before Delimiter** to preserve the source. The equivalent on **Transform** replaces the column.

4. For combined patterns select inputs → **Add Column → Column From Examples**. Type expected values for short and long inputs.

5. Read the proposed transformation before accepting it. An example with a longer prefix distinguishes a fixed character count from delimiter extraction.
