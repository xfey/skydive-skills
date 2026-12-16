---
name: qgis-georeferencer
title: "Georeferencer control points, transformations and residuals"
description: "Pair image pixels with map coordinates and fit a transformation to scanned map distortion."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Georeferencer", "GCP", "Helmert", "Polynomial", "Thin Plate Spline"]
sources:
  - title: "QGIS 3.44 · Georeferencer"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/managing_data_source/georeferencer.html"
---

# Georeferencer control points, transformations and residuals

A ground control point (GCP) ties a source pixel to a known coordinate. Its residual measures the discrepancy after fitting.

1. Open **Layer → Georeferencer → Open Raster**. Use **Add GCP Point** on a precise intersection. Enter coordinates and their CRS or choose **From Map Canvas**. Spread points around edges and through the interior.

2. In **Settings → Transformation Settings**, **Linear** writes a world file for shift and scale without rotating pixels. **Helmert** adds rotation. Both need at least two points. **Polynomial 1** needs three noncollinear points and allows shear.

![Control geometry and fit error](./assets/controls.svg)

3. Polynomial orders 2 and 3 need at least 6 and 10 points. **Thin Plate Spline** fits local distortion closely and needs dense controls. Small residuals at fitted points can hide distortion between them.

4. In the georeferencer settings, **Residual Units** switches between pixels and map units. An unusually long residual arrow can indicate a mismatched pair. Toggle that point off to compare the fit before moving it.

5. Inspect residual vectors in the **GCP table** and check independent locations. Save the `.points` file. For warped output set target CRS, resampling and filename, then click **Start Georeferencing**.
