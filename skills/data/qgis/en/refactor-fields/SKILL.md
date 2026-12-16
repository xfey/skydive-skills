---
name: qgis-refactor-fields
title: "Refactor Fields mapping and type conversion"
description: "Rebuild field order, names and types while converting values into a separate output."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Refactor fields", "Source expression", "Field mapping", "Type conversion"]
sources:
  - title: "QGIS 3.44 · Vector table"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/processing_algs/qgis/vectortable.html#refactor-fields"
  - title: "QGIS 3.44 · Expression builder"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/expressions/expression.html"
---

# Refactor Fields mapping and type conversion

Each mapping row describes one destination column. The source expression still refers to the input schema.

1. In **Processing → Toolbox** search **Refactor fields** and choose a vector input. Start with its mapping or load a template layer’s fields for a common destination schema.

2. Move rows to reorder columns, remove unwanted rows and edit output names. Removing a mapping leaves the original source column intact.

![Mapping rows become columns](./assets/controls.svg)

3. In **Source expression** use `to_int("code")` for an integer or `trim("code")` for a text identifier. Keep text for significant leading zeros. Use `try(to_int("code"), NULL)` for failed conversions.

4. Set the matching destination type and any provider-supported length or precision. Run to a new table. Input constraints and widget settings may need to be defined on the output.
