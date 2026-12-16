---
name: qgis-buffer-dissolve
title: "Buffer distance, end caps and dissolve groups"
description: "Construct offsets in layer units and remove internal boundaries globally or by key."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Buffer", "Separate outputs", "Dissolve", "Segments", "Join style"]
sources:
  - title: "QGIS 3.44 · Vector geometry"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/processing_algs/qgis/vectorgeometry.html#buffer"
---

# Buffer distance, end caps and dissolve groups

Buffer builds polygons at a distance from geometry. Dissolve combines polygons that belong to the same output group.

1. In **Processing → Toolbox → Buffer** use a projected input with suitable linear units. Positive distance expands a polygon and negative distance erodes it. A narrow part may vanish.

2. **Segments** controls straight pieces per quarter-circle. Five segments approximate a full circle with 20 edges. For lines choose round, flat or square ends and a corner **Join style**.

![Offsets and internal edges](./assets/controls.svg)

3. For a line endpoint, a flat cap stops at the last vertex. A square cap extends by the buffer distance and a round cap adds a semicircle.

4. Check **Dissolve result** to remove shared boundaries in a single operation. Leave it clear to retain one buffer per input and its attributes.

5. For groups run **Dissolve** on the separate buffers and set **Dissolve field(s)**. An empty list groups everything. **Keep disjoint features separate** splits isolated components into distinct rows.
