---
name: wps-office-pdf-measure
title: "Scale, distance and area measurements"
description: "Calibrate drawing units and snap measurement points to geometry."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS PDF", "Scale", "Distance", "Area"]
sources:
  - title: "Guide to Using Measurement Tool Feature in WPS PDF"
    url: "https://help.wps.com/c/wps-pdf-annotation-protection/2080534330534547457-guide-to-using-measurement-tool-feature-in-wps-pdf"
  - title: "WPS PDF测量工具功能使用指南"
    url: "https://help.wps.cn/c/pdf-pzybh/2080534330534547457"
---

# Scale, distance and area measurements

On the Windows PDF ribbon choose `Comment > Measure Tool`. Mac toolsets vary. Use this procedure only where the measurement tab is present.

1. Set the scale and units before drawing. At 1:100, 2 cm on the sheet represents 2 m. Screen zoom changes viewing size without calibrating scale.

2. Choose **Distance** and click the start and end points. Read length, angle and horizontal and vertical deltas separately.

![Scale · Distance · Area](./assets/pdf-measure.svg)

3. For **Perimeter** or **Area** click successive vertices, then double-click or return to the first point to finish. Area scales by the square of the linear factor.

4. Enable endpoint, midpoint, intersection or path snapping for vector drawings. With raster scans verify calibration against a known dimension.
