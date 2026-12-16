---
name: qgis-raster-calculator
title: "Raster Calculator bands, masks and output grids"
description: "Evaluate band arithmetic on a defined extent and choose a disk or on-the-fly result."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Raster Calculator", "Raster Bands", "Mask", "Resolution", "NoData"]
sources:
  - title: "QGIS 3.44 · Raster analysis"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/working_with_raster/raster_analysis.html#raster-calculator"
---

# Raster Calculator bands, masks and output grids

The calculator evaluates a formula for each result cell. Band names include a one-based index after `@`.

1. Open **Raster → Raster Calculator**. Double-click entries in **Raster Bands** to insert their quoted names. For a two-band difference use `"grid@2" - "grid@1"` with the displayed layer name.

2. A comparison like `"grid@1" >= 10` produces 1 or 0 on valid cells. Multiplying another band by this mask sets excluded valid cells to zero. Zero remains a numeric value distinct from NoData.

![A threshold mask and its result](./assets/controls.svg)

3. Set **Spatial Extent**, CRS and **Resolution** using a reference layer’s bounds and row and column counts. Mismatched resolutions trigger nearest-neighbor sampling. Pre-align grids for other resampling methods.

4. Cell width equals horizontal extent divided by column count. For square cells the vertical extent divided by row count must give the same size.

5. Choose a file and format to persist the result. Enable **Create on-the-fly raster instead of writing layer to disk** to evaluate the formula on demand. Keep the source bands accessible.
