---
name: fusion-sketch-constraints
title: "Geometric constraints for alignment, size and continuity"
description: "Choose relationships that preserve design intent while leaving independent dimensions editable."
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Constraints", "Coincident", "Symmetry", "Curvature"]
sources:
  - title: "Autodesk Fusion · Constraints in sketches"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sketch/files/SKT-CONSTRAINTS.htm"
  - title: "Autodesk Fusion · Sketch Palette reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-Sketch/files/GUID-4183A4B7-E002-4396-AD5A-7FF3C8B2F33A.htm"
  - title: "Autodesk Fusion · Fusion keyboard shortcuts reference"
    url: "https://help.autodesk.com/cloudhelp/ENU/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# Geometric constraints for alignment, size and continuity

Use **Sketch → Constraints** during sketch editing. Enable **Show Constraints** in the **Sketch Palette** to select and delete a specific relation.

- **Coincident** joins endpoints or places a point on a curve. **Midpoint** centers it on a segment. Hold **Shift** while locating a midpoint during drawing. **Concentric** shares centers without tying radii.

- **Horizontal/Vertical** follows sketch axes. **Parallel** keeps two lines aligned in direction, **Collinear** also removes their separation and **Perpendicular** fixes a right angle.

![What each constraint preserves](./assets/controls.svg)

- **Equal** ties lengths or radii. For **Symmetry** select the pair then the axis. **Fix/Unfix** locks size and position in place or releases that lock.

- **Tangent** matches tangent direction at contact. **Curvature** joins a spline to a curve with G2 continuity, matching curvature as well.
