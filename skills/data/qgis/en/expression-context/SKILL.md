---
name: qgis-expression-context
title: "Expression values, NULL handling and aggregate scope"
description: "Read fields, distinguish strings from variables and evaluate a spatial aggregate in the correct feature context."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Outer feature", "Filter", "Aggregate", "Select Features by Expression", "Fields and Values"]
sources:
  - title: "QGIS 3.44 · Expression builder"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/expressions/expression.html#the-expression-string-builder"
  - title: "QGIS 3.44 · Expression functions"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/expressions/functions_list.html#aggregate"
---

# Expression values, NULL handling and aggregate scope

An expression runs in a context supplied by its dialog. The current feature can change inside an aggregate filter.

1. Open **Select Features by Expression** with **⌘F3** (**Ctrl+F3**). Under **Fields and Values** choose a field. Use **10 Samples** for a quick list or **All Unique** for distinct values. Double-click to insert.

2. Use `"name"` for a field, `'name'` for literal text and `@map_scale` for a context variable. Test nulls with `IS NULL`. The expression `coalesce("name",'')` substitutes empty text for NULL.

![Nested expression context](./assets/controls.svg)

3. On a polygon layer try `aggregate('points','count',1,filter:=within($geometry,geometry(@parent))) > 0` using the actual point layer name. This selects polygons containing at least one interior point.

4. Inside the filter `$geometry` is the candidate point and `@parent` is the outer polygon feature. In a calculator omit `> 0` to return the count itself. The preview evaluates one feature at a time.
