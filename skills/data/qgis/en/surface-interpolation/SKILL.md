---
name: qgis-surface-interpolation
title: "IDW and TIN interpolation from elevation samples"
description: "Build a continuous grid with distance weighting or triangle facets and specify cell size."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["IDW", "TIN", "Interpolation", "Pixel size", "Break lines"]
sources:
  - title: "QGIS 3.44 · Interpolation"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/processing_algs/qgis/interpolation.html"
---

# IDW and TIN interpolation from elevation samples

Interpolation estimates unsampled values. The sampling pattern limits useful detail even on a fine output grid.

1. In **Processing → Toolbox** open **IDW Interpolation**. Select a point layer and numeric attribute or geometry Z and add it to the input list. Use a projected CRS for consistent distances.

2. **Distance coefficient P** sets weights proportional to `1 / d^P`. At P = 2 doubling the distance quarters the weight. Larger powers make nearby samples dominate.

![From samples to cells](./assets/controls.svg)

3. Compare IDW with a linear TIN at identical extent and cell size. IDW can return estimates beyond the sample hull, where all support comes from one side.

4. Use **TIN Interpolation** to triangulate samples. Linear interpolation gives planar facets. Add break lines to constrain triangle edges along discontinuities. Outside the triangulation no facet supplies a value.

5. Set output extent and pixel size together. Halving both cell dimensions roughly quadruples the cell count. Save the triangulation output to inspect long triangles across sparse areas.
