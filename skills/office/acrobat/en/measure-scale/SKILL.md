---
name: acrobat-measure-scale
title: "Measurement scale, distance, perimeter and area"
description: "Calibrate a drawing from a known span and snap measurement vertices to page geometry."
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: en
os: [macos, windows]
tags: ["Measuring tool", "Scale Ratio", "Perimeter", "Area"]
sources:
  - title: "Use grids, guides, and measurements in PDFs"
    url: "https://helpx.adobe.com/acrobat/using/grids-guides-measurements-pdfs.html"
  - title: "Customize geospatial measurements"
    url: "https://helpx.adobe.com/acrobat/desktop/edit-documents/geospatial-pdfs/change-measurements.html"
---

# Measurement scale, distance, perimeter and area

Calibrate a drawing from a known span and snap measurement vertices to page geometry.

1. Choose `All tools > Measure object > Measuring tool`. Right-click the page and choose **Change Scale Ratio and Precision**. Set drawing and real units, for example 1 mm to 100 mm. Precision controls displayed decimals.

2. Use **Distance** on a dimensioned span. If 20 mm represents 2 m, use 1∶100. Check **Preferences > Measuring (2D)** for an embedded scale override. Viewer zoom does not calibrate a plan.

![On paper → 20 mm · Scale 1 ∶ 100 → 2 m · 20 × 30 mm → 6 m²](./assets/measure-scale.svg)

3. Snap to endpoints for distance. Click both ends and place the dimension line. For **Perimeter**, click successive vertices and double-click the last point. For **Area**, click the starting vertex to close the polygon.

4. Enable **Measurement Markup** to retain results as comments. Doubling the scale factor doubles lengths and quadruples areas. Recheck a known dimension on sheets drawn to a different scale.
