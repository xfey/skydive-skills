---
name: after-effects-collapse-vector-pipeline
title: "Continuous rasterization and collapsed transformations"
description: "Distinguish the vector and precomp switches, preserve resolution and control nested 3D interactions."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Continuously Rasterize", "Collapse Transformations", "Illustrator", "render order"]
sources:
  - title: "Precomposing, nesting, and pre-rendering After Effects compositions"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-compositions/precomposing-and-nesting/precomposing-nesting-pre-rendering.html"
  - title: "Adjust layer properties in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-layers/layer-properties/layer-properties.html"
---

# Continuous rasterization and collapsed transformations

The same sun icon has two jobs. On an AI layer it redraws vectors. On a nested comp it combines transforms across the boundary.

1. In the source composition press **F4** if needed to show switches. Enable **Continuously Rasterize** on imported Illustrator layers. Shape and text layers already rasterize continuously.

2. Nest the source. When scaling the outer layer above **100%**, enable **Collapse Transformations** to combine inner and outer transforms before rasterization. Inspect at full resolution.

![Rasterization boundary · Vector source · Flat precomp · Collapsed](./assets/diagram.svg)

3. To let the master camera see depth, enable 3D on the inner artwork and the nested layer. Separate inner elements in Z and orbit the outer camera.

4. An ordinary raster layer evaluates masks, effects, then transforms. Continuous rasterization puts transforms before effects. Compare blur radius at both ends of the zoom.

5. If a group effect breaks 3D intersections, nest the camera and the whole 3D scene in a finishing comp. Leave collapse off at this last boundary and grade the rendered result there.
