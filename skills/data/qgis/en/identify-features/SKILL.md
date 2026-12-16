---
name: qgis-identify-features
title: "Identify Features across overlapping layers"
description: "Choose which layers answer a map click and read derived geometry values alongside stored attributes."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Current Layer", "Stop at first", "Top Down", "Identify Features", "Identify Results"]
sources:
  - title: "QGIS 3.44 · General tools"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/introduction/general_tools.html#identify"
  - title: "QGIS 3.44 · Attribute table"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/working_with_vector/attribute_table.html#exploring-features-attributes-through-the-identify-tool"
---

# Identify Features across overlapping layers

Identify reports the features and raster pixels under the pointer. The selection set can remain unchanged.

1. Choose **View → Identify Features** with **⌘⇧I** (**Ctrl+Shift+I**), then click the map. Use the mode selector in **Identify Results** to set search scope.

2. **Current Layer** uses the layer selection in the Layers panel. **Top Down, Stop at First** returns hits from the first eligible layer encountered, so an upper raster may answer before a vector.

![Layers queried at one location](./assets/controls.svg)

3. **Top Down** collects hits across layers. **Layer Selection** presents a menu of candidates at the clicked position. A layer excluded from identification in project properties is skipped.

4. Expand a layer and feature in the results tree. Compare stored fields with derived lengths or areas and their displayed units. For raster results read each band value at the clicked cell.
