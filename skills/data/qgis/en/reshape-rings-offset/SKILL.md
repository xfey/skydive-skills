---
name: qgis-reshape-rings-offset
title: "Reshape, interior rings and parallel offsets"
description: "Replace part of a boundary, carve a hole or produce a parallel line copy."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Reshape Features", "Add Ring", "Offset Curve", "Fill Ring", "Delete Ring"]
sources:
  - title: "QGIS 3.44 · Editing vector features"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/working_with_vector/editing_geometry_attributes.html#reshape-features"
---

# Reshape, interior rings and parallel offsets

These digitizing tools act on an existing geometry. Their sketch controls which portion changes.

1. Enable editing and open **Edit → Edit Geometry → Reshape Features**. Cross the edge twice and right-click. The segment of the sketch between crossings replaces part of the boundary.

2. Use **Add Ring** to draw a closed hole inside one polygon. **Fill Ring** cuts the hole and creates a separate feature occupying it. Supply its attributes when prompted.

![Boundary edits](./assets/controls.svg)

3. With **Delete Ring**, click a vertex of the inner boundary to remove the hole. A separate polygon inside the ring retains its own record.

4. For **Offset Curve** click a line, move to the desired side and enter the distance. Click to replace it or hold **⌘** (**Ctrl**) on the second click to create a copy.

5. To use a background edge as the source, enable snapping and hold **⌘** (**Ctrl**) on both picks. The offset copy is added to the active editable layer.
