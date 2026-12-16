---
name: sketchup-projected-textures
title: "Projected textures on curves and terrain"
description: "Transfer a single planar map across many facets without restarting the tile on each face."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Projected Textures", "Paint Bucket", "Terrain", "Mapping"]
sources:
  - title: "SketchUp · Materials, Textures, and Environments"
    url: "https://help.sketchup.com/en/sketchup/adding-colors-and-textures-materials"
  - title: "SketchUp · Positioning Textures"
    url: "https://help.sketchup.com/en/sketchup/positioning-textures"
  - title: "SketchUp · Importing and Using 2D Images"
    url: "https://help.sketchup.com/en/sketchup/importing-and-using-2d-images"
---

# Projected textures on curves and terrain

**File → Import → Use as Texture** places the image on a flat source face. For terrain, make that face horizontal above the mesh. For a curved elevation, face the source toward the target.

- On the source use **Texture → Position** to set orientation and footprint. Projection travels normal to that face. A tilted source changes where every point lands.

- Right-click the source face → **Texture → Projected**. Press `B` and sample the marked face with **⌘** (Windows **Alt**). Sampling after enabling projection carries the mapping.

![Source plane  ·  normal rays · Continuous surface map](./assets/controls.svg)

- Paint the softened surface inside the target group. If opening the group switches tools, reactivate Paint Bucket with the sampled material. For unsmoothed terrain select the receiving facets together. Painting the closed container can leave directly textured faces unchanged.

- View along the projection direction to assess registration. Near-parallel side walls stretch the image because they occupy very little area on the source. Use another projection plane for those faces.

- To revise the alignment, reposition the source, sample again and repaint. The painted mesh retains its mapping after the temporary source face is removed.
