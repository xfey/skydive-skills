---
name: qgis-raster-clipping
title: "Clip raster by extent or by polygon mask"
description: "Choose a rectangular pixel window or preserve a polygon outline using NoData or an alpha band."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Input raster", "Clip by extent", "Mask layer", "Clip raster by extent", "Clip raster by mask layer"]
sources:
  - title: "QGIS 3.44 · GDAL raster extraction"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/processing_algs/gdal/rasterextraction.html#clip-raster-by-extent"
---

# Clip raster by extent or by polygon mask

A raster file still has rectangular dimensions when the valid region follows an irregular mask.

1. In **Processing → Toolbox** open GDAL **Clip raster by extent**. Pick the input and draw an extent or calculate it from a layer. A polygon layer here contributes its bounding rectangle.

2. For a typed extent use the field order `xmin, xmax, ymin, ymax`. Check the CRS shown beside the coordinates when the canvas and input raster use different systems.

![Rectangle versus valid pixels](./assets/controls.svg)

3. For a polygon boundary use **Clip raster by mask layer** and set the polygon mask. Match the output extent to the mask to remove unused outer rows and columns.

4. Set a representable NoData value outside the valid data range for analysis. **Create an output alpha band** marks transparency separately and preserves legitimate zero values.

5. Enable **Keep resolution of input raster** for the existing cell size. Matching pixel size alone leaves grid origins unconstrained. For pixel arithmetic also align origins and CRS.
