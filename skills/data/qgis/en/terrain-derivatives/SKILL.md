---
name: qgis-terrain-derivatives
title: "DEM hillshade, slope, aspect and contour intervals"
description: "Select a terrain derivative and reconcile horizontal, vertical and angle units."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Slope", "Aspect", "Contour", "Raster analysis", "Hillshade"]
sources:
  - title: "QGIS 3.44 · GDAL raster analysis"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/processing_algs/gdal/rasteranalysis.html#hillshade"
  - title: "QGIS 3.44 · GDAL raster extraction"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/processing_algs/gdal/rasterextraction.html#contour"
---

# DEM hillshade, slope, aspect and contour intervals

A DEM supplies elevations. Shading represents illumination, slope represents steepness and aspect represents downslope direction.

1. Open **Processing → Toolbox → GDAL → Raster analysis**. Use a suitable projected DEM and match vertical to horizontal units. In **Hillshade** set light azimuth and altitude to write a shaded band.

2. Run **Slope** in degrees or select percent. Percent slope is `100 × rise / run`, so a 45° incline is 100%. Do not interpret shade brightness as slope.

![Reading a height surface](./assets/controls.svg)

3. **Aspect** defaults to azimuth clockwise from north, with east at 90°. Flat cells have no downslope direction. Keep them distinct from north-facing cells when coding NoData.

4. Search GDAL **Contour** and choose the elevation band, interval, offset and elevation field. With interval 10 and offset 2, lines follow levels 2, 12, 22 and so on in elevation units.
