---
name: qgis-field-calculator
title: "Field Calculator updates and virtual fields"
description: "Choose a stored result or a recalculated expression and control which rows receive values."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Update existing field", "Create a new field", "Virtual field", "Field Calculator", "Only update selected features"]
sources:
  - title: "QGIS 3.44 · Attribute table"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/working_with_vector/attribute_table.html#using-the-field-calculator"
  - title: "QGIS 3.44 · Expression builder"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/expressions/expression.html#writing-an-expression"
---

# Field Calculator updates and virtual fields

A provider field stores a value. A virtual field stores the expression in the layer definition and evaluates it when read.

1. Press **F6**, then **⌘I** (**Ctrl+I**) for **Field Calculator** and inspect **Only update selected features**. Clear it for a layer-wide calculation. Unprocessed rows of a new stored field normally start as NULL.

2. Choose **Create a new field** and set name and output type. For a decimal ratio use `CASE WHEN "total" > 0 THEN 1.0 * "part" / "total" END`. Other rows return NULL.

![Where the calculation lives](./assets/controls.svg)

3. Use **Update existing field** for a one-time replacement. Its type constrains the result. Apply and save layer edits to write the provider values.

4. Enable **Create virtual field** for derived values that follow edits, including `$area`. Save the project to keep the formula. Export the layer to materialize its current results.
