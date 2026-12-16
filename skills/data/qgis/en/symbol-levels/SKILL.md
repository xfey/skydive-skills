---
name: qgis-symbol-levels
title: "Symbol levels and feature rendering order"
description: "Draw line casings in passes and sort overlapping features by attribute or expression."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Symbol Levels", "Feature rendering order", "Simple Line", "Layer Rendering"]
sources:
  - title: "QGIS 3.44 · Vector layer properties"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/working_with_vector/vector_properties.html#symbol-levels"
  - title: "QGIS 3.44 · Symbol selector"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/style_library/symbol_selector.html#line-symbols"
---

# Symbol levels and feature rendering order

Symbol levels order components of symbols across features. Feature sorting controls the order of records.

1. In **F7 → Symbology** build a line symbol with a wide dark **Simple Line** below a narrower light stroke. With ordinary drawing each complete symbol crosses the previous one.

2. Open **Advanced → Symbol Levels** and check **Enable symbol levels**. Give every outer casing level 0 and every inner stroke level 1. Lower numbers paint first and the inner strokes connect across junctions.

![Line junctions and object order](./assets/controls.svg)

3. To order whole features expand **Layer Rendering** and enable **Control feature rendering order**. Open the sort dialog and choose a field or expression.

4. **Ascending** puts high values on top. Sort by `$area` descending to draw small polygons last. Add a second key to break ties and specify where NULLs draw.
