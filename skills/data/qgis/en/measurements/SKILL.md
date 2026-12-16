---
name: qgis-measurements
title: "Ellipsoidal measurements and planar geometry expressions"
description: "Choose the measurement surface and units for interactive tools, areas and lengths."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["$area", "area($geometry)", "length($geometry)", "Measurements", "Ellipsoid"]
sources:
  - title: "QGIS 3.44 · Map view"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/map_views/map_view.html#measuring"
  - title: "QGIS 3.44 · Expression functions"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/expressions/functions_list.html#geometry-functions"
---

# Ellipsoidal measurements and planar geometry expressions

The canvas, project ellipsoid and geometry coordinates can use three different reference frames.

1. In **Project → Properties → General → Measurements** set **Ellipsoid** and distance and area units. **None / Planimetric** switches off ellipsoidal calculation.

2. Choose **View → Measure → Measure Area** with **⌘⇧J** (**Ctrl+Shift+J**) or **Measure Line** with **⌘⇧M** (**Ctrl+Shift+M**). Click vertices and right-click to finish.

![Measurement surfaces](./assets/controls.svg)

3. In the Field Calculator, `$area` and `$length` honor the project ellipsoid and corresponding output units. Changing the display CRS alone does not rewrite stored values.

4. `area($geometry)` and `length($geometry)` are planar in the geometry CRS. Geographic coordinates yield square degrees or degrees. Transform to a suitable projected CRS before computing planar metric values.
