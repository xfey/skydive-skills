---
name: qgis-zonal-sampling
title: "Zonal statistics and point sampling of rasters"
description: "Attach band summaries to polygons or extract individual pixel values at point locations."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Zonal statistics", "Sample raster values", "Zonal histogram"]
sources:
  - title: "QGIS 3.44 · Raster analysis algorithms"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/processing_algs/qgis/rasteranalysis.html#zonal-statistics"
---

# Zonal statistics and point sampling of rasters

The vector geometry determines the sampling unit. Zones summarize an area and points read individual locations.

1. Open **Processing → Toolbox → Zonal statistics**. Choose the polygon input, raster and band. Set a field prefix to keep results from different bands distinct.

2. Select count, sum and mean for continuous values. Count reflects valid raster contributions and can differ from the polygon’s area. For class codes, the majority statistic returns the most frequent value.

![Spatial support of a sample](./assets/controls.svg)

3. Use **Zonal histogram** for a field per unique raster value. Each field records how many pixels of that class fall in the zone. Limit this operation to a manageable set of distinct codes.

4. For points run **Sample raster values**. Choose the point and raster layers and a prefix. The output keeps point attributes and appends a field per sampled band.

5. Points in the same cell can receive the same value. Outside coverage or at NoData cells inspect missing values separately from valid zeros before summarizing.
