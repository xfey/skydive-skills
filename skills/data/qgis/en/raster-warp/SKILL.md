---
name: qgis-raster-warp
title: "Warp reprojection and resampling kernels"
description: "Set the target grid and choose nearest, bilinear or cubic sampling for the band semantics."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Nearest Neighbour", "Bilinear", "Cubic", "Raster projections", "Warp (reproject)"]
sources:
  - title: "QGIS 3.44 · GDAL raster projections"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/processing_algs/gdal/rasterprojections.html#warp-reproject"
---

# Warp reprojection and resampling kernels

Warp maps output cell centers back to source coordinates and estimates values from neighboring cells.

1. In **Processing → Toolbox → GDAL → Raster projections** open **Warp (reproject)**. Set **Target CRS** and output resolution in target units. Override the source CRS only when its definition is missing or incorrect.

2. Set the target extent and its CRS together. A cell size of 10 in a meter-based target is 10 m, while a geographic target interprets the same entry as degrees.

![Samples near an output center](./assets/controls.svg)

3. **Nearest Neighbour** copies a source cell and preserves discrete class codes. A boundary may appear stepped when the new grid rotates.

4. **Bilinear (2x2 Kernel)** weights a 2 × 2 neighborhood by position. **Cubic (4x4 Kernel)** uses a 4 × 4 neighborhood for smoother continuous surfaces and can overshoot the local range.

5. Choose a floating output type for fractional results and set output NoData for uncovered cells. A smaller pixel size increases the cell count without increasing source detail.
