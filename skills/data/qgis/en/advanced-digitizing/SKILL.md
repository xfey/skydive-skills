---
name: qgis-advanced-digitizing
title: "Advanced Digitizing distance and angle locks"
description: "Constrain a new segment with distance, direction, parallel or perpendicular construction."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Advanced Digitizing", "Distance", "Angle", "Perpendicular", "Parallel"]
sources:
  - title: "QGIS 3.44 · Editing vector features"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/working_with_vector/editing_geometry_attributes.html#the-advanced-digitizing-panel"
---

# Advanced Digitizing distance and angle locks

A distance lock describes a circle around the previous point. An angle lock limits the next point to a ray.

1. Use a projected map CRS. Press **⌘4** (**Ctrl+4**) for **View → Panels → Advanced Digitizing**. Activate a compatible capture tool on an editable layer and enable the panel’s CAD tools.

2. Place a start vertex. Press **D**, enter a distance in map units and press **Enter** to lock it. Press **A**, enter degrees and confirm with **Enter**. Click the constrained point to place it.

![Constraints on the next vertex](./assets/controls.svg)

3. Type **X** or **Y** to constrain one coordinate. **⇧X** or **⇧Y** switches that input to a displacement from the previous vertex. **⇧A** switches the angle reference.

4. Absolute angles run counterclockwise from the positive X axis. Switch to relative angle for a turn from the previous segment. The lock icon releases a constraint.

5. Press **P** once for **Perpendicular** or twice for **Parallel**, then click a reference edge. **C** toggles **Construction mode** for reference clicks that add no feature vertices.
