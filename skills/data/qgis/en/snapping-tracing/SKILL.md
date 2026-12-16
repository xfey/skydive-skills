---
name: qgis-snapping-tracing
title: "Snapping tolerance, tracing and overlap control"
description: "Route a sketch along existing edges and constrain new polygons against neighboring features."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Snapping", "Vertex", "Segment", "Area", "Tracing", "Avoid Overlap"]
sources:
  - title: "QGIS 3.44 · Editing vector features"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/working_with_vector/editing_geometry_attributes.html#snapping-properties"
---

# Snapping tolerance, tracing and overlap control

Snapping finds a target near the pointer. Tracing follows connected edges between two snapped locations.

1. Open **Project → Snapping Options** or show the **Snapping** toolbar. Press **S** to toggle snapping. Choose **Active Layer**, **All Layers** or **Advanced Configuration** for per-layer rules.

2. **Vertex** targets nodes, **Segment** reaches the closest point on an edge and **Area** accepts a polygon interior. Pixel tolerance holds screen distance constant. Map units keep coordinate distance constant across zoom levels.

![Targets and accepted paths](./assets/controls.svg)

3. **Enable Snapping on Intersection** also targets crossings of eligible segments, even when neither line has a vertex at that crossing.

4. While digitizing press **T** for **Enable Tracing**. Snap the start and hover a connected destination. Click to accept the path. A positive tracing offset shifts left along the drawing direction.

5. For adjacent polygons choose **Avoid Overlap on Active Layer**. Sketch across the existing boundary and finish. QGIS removes the overlapping area from the new polygon, which can disappear if fully covered.
