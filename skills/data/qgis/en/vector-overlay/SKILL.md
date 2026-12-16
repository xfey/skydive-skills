---
name: qgis-vector-overlay
title: "Clip, Intersection, Difference and Union"
description: "Choose a vector overlay by retained area, boundary splits and output attribute columns."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Clip", "Intersection", "Difference", "Union", "Dissolve"]
sources:
  - title: "QGIS 3.44 · Vector overlay"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/processing_algs/qgis/vectoroverlay.html"
  - title: "QGIS 3.44 · Vector geometry"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/processing_algs/qgis/vectorgeometry.html#dissolve"
---

# Clip, Intersection, Difference and Union

In **Processing → Toolbox** use A as the input and B as the overlay. Compare two overlapping polygons to separate geometry from field propagation.

1. **Clip** cuts A to the area covered by B polygons and keeps A fields. **Intersection** splits by matching features and carries selected fields from both inputs. Set a prefix for duplicate names.

2. **Difference** returns A outside B, retaining A fields. Swap inputs for B outside A. **Symmetrical difference** returns both exclusive portions.

![Polygon result and field origin](./assets/controls.svg)

3. **Union** keeps both footprints and splits them at intersections. A-only and B-only pieces have NULLs for fields from the absent side.

4. To erase internal seams run **Dissolve** on the output. Recalculate stored area fields after overlay because inherited attribute values still describe the original features.
