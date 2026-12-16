---
name: qgis-filters-selection
title: "Provider filters, table filters and temporary selections"
description: "Limit the records exposed by a layer or narrow only the rows shown or selected for an operation."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Provider Feature Filter", "Table filter", "Selection", "Query Builder"]
sources:
  - title: "QGIS 3.44 · Vector layer properties"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/working_with_vector/vector_properties.html#source-properties"
  - title: "QGIS 3.44 · Attribute table"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/working_with_vector/attribute_table.html#filtering-features"
---

# Provider filters, table filters and temporary selections

The same condition has different scope in a provider query, the attribute table and a selection.

1. On a supported vector layer press **⌘F** (**Ctrl+F**) for **Layer → Filter**. In **Query Builder** test a provider clause such as `"code" IS NOT NULL` without a leading `WHERE`.

2. The **Provider Feature Filter** under **Layer Properties → Source** limits drawing, counts and Processing input. Clear the clause to expose the other records again.

![Where a condition takes effect](./assets/controls.svg)

3. Press **F6** and use the lower-left table filter to restrict displayed rows. A table expression can use QGIS functions unavailable in the provider dialect.

4. **⌘F3** (**Ctrl+F3**) selects matching features among those exposed. In a Processing dialog explicitly enable **Selected features only** to pass that subset.
