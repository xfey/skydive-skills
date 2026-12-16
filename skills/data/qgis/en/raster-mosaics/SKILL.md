---
name: qgis-raster-mosaics
title: "Virtual raster mosaics, band stacks and Merge"
description: "Combine tiles through a VRT descriptor or write pixel values into a standalone raster."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["VRT", "Build virtual raster", "Merge", "Mosaic", "Band stack"]
sources:
  - title: "QGIS 3.44 · GDAL raster utilities"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/processing_algs/gdal/rastermiscellaneous.html#build-virtual-raster"
---

# Virtual raster mosaics, band stacks and Merge

A mosaic expands spatial coverage. A band stack combines aligned variables at the same locations.

1. In **Processing → Toolbox → Build virtual raster** add compatible raster inputs in order. Reproject mismatched CRSs first. Allowing projection differences alone leaves pixels untransformed.

2. For a mosaic leave **Place each input file into a separate band** off. Choose the resolution strategy and source NoData so valid tiles can show through empty cells.

![Mosaics and storage](./assets/controls.svg)

3. The highest-resolution strategy chooses the smallest source pixel size. Lowest resolution chooses the largest, reducing output dimensions for the same extent.

4. Enable that option for aligned single-band inputs to make a band stack. Input order determines the band numbers. The `.vrt` file references the original paths, which must stay accessible.

5. Choose GDAL **Merge** for a materialized raster. Set output type and NoData explicitly. In overlapping areas later valid inputs overwrite earlier values, so order determines precedence.
