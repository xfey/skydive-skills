---
name: qgis-geometry-generator
title: "Geometry Generator symbol layers"
description: "Draw derived points, boundaries and buffers inside a symbol without creating features."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Point on surface", "Rings", "Buffer polygon", "Geometry Generator", "Point / MultiPoint"]
sources:
  - title: "QGIS 3.44 · Symbol selector"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/style_library/symbol_selector.html#the-geometry-generator"
  - title: "QGIS 3.44 · Expression functions"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/expressions/functions_list.html#geometry-functions"
---

# Geometry Generator symbol layers

The geometry expression runs at render time. Selection and attribute editing still target the source geometry.

1. Open **F7 → Symbology**, click the symbol and add a symbol layer with **+**. Set **Symbol layer type → Geometry Generator**. Keep the original layer in the stack to show both shapes.

2. For polygons choose **Point / MultiPoint** and enter `point_on_surface($geometry)` for a marker inside the polygon. A centroid can fall outside a concave shape.

![Derived shapes at render time](./assets/controls.svg)

3. For a line result use `boundary($geometry)` on a polygon and style the resulting rings. For **Polygon / MultiPolygon** use `buffer($geometry,10)` around a line in map-unit mode.

4. Match the output geometry type to the expression and edit the child symbol. For a reusable dataset run **Geometry by expression** in the Processing toolbox.
