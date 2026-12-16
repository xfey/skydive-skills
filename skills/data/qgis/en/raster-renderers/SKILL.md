---
name: qgis-raster-renderers
title: "Raster color ramps, RGB bands and contrast limits"
description: "Map one band to colors, assemble an RGB composite or shade a DEM without changing cell values."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Singleband pseudocolor", "Multiband color", "Contrast enhancement", "Hillshade"]
sources:
  - title: "QGIS 3.44 · Raster layer properties"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/working_with_raster/raster_properties.html#symbology-properties"
---

# Raster color ramps, RGB bands and contrast limits

The raster renderer changes the display. Raster Calculator still reads the original band values.

1. Select a raster and open **F7 → Symbology → Singleband pseudocolor**. Choose the band, range and color ramp, then **Classify**. **Linear** blends stops, **Discrete** creates steps and **Exact** colors matching values only.

2. For **Multiband color** assign the red, green and blue display channels by band meaning. Switching channel order creates a different composite from the same pixels.

![Display mapping from raster bands](./assets/controls.svg)

3. For **Contrast enhancement** try **Stretch to MinMax**. Under **Min / Max Value Settings** compare the full range with a cumulative 2–98% cut to reduce outlier influence. Use whole-raster statistics for a fixed stretch.

4. **Current Canvas** samples the extent when statistics are computed. **Updated Canvas** recalculates them as the view changes, so identical values can change color after a pan.

5. For a DEM choose **Hillshade**. Set azimuth clockwise from north and altitude above the horizon. Change the light direction live or blend the shade over a color ramp.
