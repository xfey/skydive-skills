---
name: bambu-studio-measure
title: "Measure edges, diameters and offsets"
description: "Read geometric features and separate true distance from its XYZ components."
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Measure", "Shift + left-click", "Esc", "Distance XYZ"]
sources:
  - title: "Bambu Lab Wiki · Measurement tool"
    url: "https://wiki.bambulab.com/en/software/bambu-studio/measurement_tool"
  - title: "BambuStudio · GLGizmoMeasure.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Gizmos/GLGizmoMeasure.cpp"
  - title: "BambuStudio · UI strings"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Measure edges, diameters and offsets

**Prepare → Measure** (**U** on macOS, Windows and Linux) operates on selected geometry. Select both objects before opening the tool to measure across their gap.

- Hover to identify a vertex, edge or plane, then click the highlighted feature. Use **Shift + left-click** for a point on the surface and **Esc** to undo a pick.

- Pick the circular rim to read radius and diameter. A short straight segment indicates the picker caught an individual facet edge.

![Circle diameter / XYZ components](./assets/controls.svg)

- Pick a second feature. Use **Distance XYZ** for a single-axis offset and the straight distance for the full diagonal. Offsets of 3 and 4 mm in XY give 5 mm at equal Z.

- For an angle, select two lines or planar faces. Reselect a flat region away from fillets if the measured normal belongs to a bevel.
