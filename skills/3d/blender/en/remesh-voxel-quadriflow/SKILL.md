---
name: blender-remesh-voxel-quadriflow
title: "Voxel Remesh and QuadriFlow resolution controls"
description: "Choose between uniform volume sampling and a target quad budget while preserving selected surface attributes."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Voxel Remesh", "QuadriFlow", "Sculpt Mode", "Topology"]
sources:
  - title: "Blender 4.5 · Remeshing"
    url: "https://docs.blender.org/manual/en/4.5/modeling/meshes/retopology.html"
  - title: "Blender 4.5 · Remesh"
    url: "https://docs.blender.org/manual/en/4.5/sculpt_paint/sculpting/tool_settings/remesh.html"
---

# Voxel Remesh and QuadriFlow resolution controls

Both operators replace base topology and ignore unapplied modifiers. A live Multiresolution modifier prevents remeshing.

- Open **Object Data Properties → Remesh** in Object Mode. Choose **Voxel** for uniform spacing and merging intersecting volumes. Apply scale with **Ctrl+A → Scale** for predictable sizing.

- In Sculpt Mode with Dyntopo off press **R** to preview **Voxel Size**, hold **Shift** for precision, confirm and run **Ctrl+R** or **F3 → Voxel Remesh**.

- Halving voxel size gives roughly four times as many faces over the same area. Keep several cells across thin features. **Adaptivity** above zero simplifies flat areas and can add triangles.

![Sampling and surface flow](./assets/controls.svg)

- For directional quad flow use **F3 → QuadriFlow Remesh** in Object Mode. Set **Faces** for an approximate count or **Ratio** for a fraction of the source. A different **Seed** changes routing.

- **Preserve Sharp** and **Preserve Mesh Boundary** constrain QuadriFlow. **Preserve Attributes** reprojects supported data. New vertex indices invalidate correspondence with existing morph targets.
