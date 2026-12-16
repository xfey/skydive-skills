---
name: qgis-datum-transformations
title: "Datum transformations and coordinate operation grids"
description: "Choose a transformation by source, destination, coverage, accuracy and local grid availability."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Area of use", "Grid correction", "Coordinate operation", "Transformations", "CRS and Transforms"]
sources:
  - title: "QGIS 3.44 · Coordinate reference systems"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/working_with_projections/working_with_projections.html#datum-transformations"
  - title: "QGIS 3.44 · QGIS configuration"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/introduction/qgis_configuration.html#transformations-properties"
---

# Datum transformations and coordinate operation grids

A CRS pair can have several valid operations. The best published accuracy may apply only inside a limited region.

1. Open **Project → Properties → Transformations**. Add a pair with the layer CRS as source and the map or output CRS as destination.

2. Compare the area of use with the full data extent. Among operations covering it, compare the stated accuracy in meters. Unknown accuracy gives no numeric guarantee.

![Choosing an operation](./assets/controls.svg)

3. Inspect a grayed-out operation to identify missing transformation grids. Use the offered download when available and reselect the operation after installation.

4. Allow fallback only if a different operation is acceptable outside the grid. Application defaults in **Settings → Options → CRS and Transforms → Coordinate Transforms** can be overridden for this project.
