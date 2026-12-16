---
name: qgis-feature-capture
title: "Feature capture with straight, streamed and curved segments"
description: "Switch drawing methods within one sketch and distinguish finishing a feature from saving layer edits."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Digitize with Segment", "Stream Digitizing", "Digitize with Curve", "Toggle Editing", "Add Point Feature"]
sources:
  - title: "QGIS 3.44 · Editing vector features"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/working_with_vector/editing_geometry_attributes.html#adding-features"
  - title: "QGIS 3.44 · Attribute table"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/working_with_vector/attribute_table.html#editing-attribute-values"
---

# Feature capture with straight, streamed and curved segments

The active layer determines the feature type. The capture method determines how QGIS places intermediate vertices.

1. Enable **Layer → Toggle Editing** on a writable layer. Use **Add Point Feature**, **Add Line Feature** or **Add Polygon Feature** on the digitizing toolbar. One click locates a point.

2. For lines and polygons choose **Digitize with Segment** and click each vertex. **Backspace** removes the most recent node during capture. **S** toggles snapping to configured targets.

![Vertex placement during capture](./assets/controls.svg)

3. Use **R** for **Stream Digitizing** to sample the moving pointer. Switch to **Digitize with Curve** using **⌘⇧G** (**Ctrl+Shift+G**) to place an intermediate arc point and endpoint. Storage support determines whether true curves survive.

4. Right-click to finish a line or close a polygon. Accept the attribute form if it opens. Use **Save Layer Edits** to write completed features to the source.
