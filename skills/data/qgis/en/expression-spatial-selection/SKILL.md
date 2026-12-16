---
name: qgis-expression-spatial-selection
title: "Select by expression and spatial predicate"
description: "Combine attribute tests with location checks using replacement, addition, removal or intersection of selections."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Select Features by Expression", "Select by location", "Within", "Intersect", "Touch"]
sources:
  - title: "QGIS 3.44 · Attribute table"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/working_with_vector/attribute_table.html#selecting-features"
  - title: "QGIS 3.44 · Vector selection"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/processing_algs/qgis/vectorselection.html#select-by-location"
---

# Select by expression and spatial predicate

A selection stores feature IDs on the target layer. Switching active layers changes which set the next command uses.

1. Press **⌘F3** (**Ctrl+F3**) for **Edit → Select → Select Features by Expression**. Double quotes name a field and single quotes delimit text, as in `"type" = 'A' AND "value" IS NOT NULL`.

2. Use the selection button menu. **Add to Current Selection** takes the union, **Remove from Current Selection** subtracts matches and **Filter Current Selection** keeps matching selected IDs.

![Point against polygon](./assets/controls.svg)

3. Open **Processing → Toolbox → Select by location**. Put the layer to select first. For points against polygons, **are within** excludes boundary points while **intersect** includes them.

4. Choose selection within the current selection to require both tests. Press **⇧F6** on the target layer to open just those rows. **⌘⇧A** (**Ctrl+Shift+A**) clears its selection.
