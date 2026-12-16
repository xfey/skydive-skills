---
name: blender-dyntopo-detail
title: "Dyntopo refinement and detail units"
description: "Choose brush, pixel or object-space detail and control when edges split or collapse."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Dyntopo", "Sculpt Mode", "Constant Detail", "Detail Flood Fill"]
sources:
  - title: "Blender 4.5 · Dyntopo"
    url: "https://docs.blender.org/manual/en/4.5/sculpt_paint/sculpting/tool_settings/dyntopo.html"
  - title: "Blender 4.5 · Remesh"
    url: "https://docs.blender.org/manual/en/4.5/sculpt_paint/sculpting/tool_settings/remesh.html"
---

# Dyntopo refinement and detail units

Dynamic topology retessellates the brush region during sculpting. The resulting triangles change vertex indices and may disrupt UVs.

- In **Sculpt Mode → header → Dyntopo**, turn on the checkbox and open the adjacent popover. Use **R** over the mesh to preview detail size.

- **Relative Detail** measures screen pixels. Reducing the pixel value or zooming in creates finer triangles. **Brush Detail** sets size as a percentage of brush radius.

- **Constant Detail** uses object space. Higher resolution produces shorter edges regardless of zoom. Use the eyedropper to match an existing region.

![Refinement across a stroke](./assets/controls.svg)

- Choose **Subdivide Edges** to add detail, **Collapse Edges** to simplify, or **Subdivide Collapse** to both refine and reduce as the brush moves.

- In Constant or **Manual Detail**, run **F3 → Detail Flood Fill** to distribute detail across the mesh. **Ctrl+R** runs this with Dyntopo enabled and Voxel Remesh when disabled.
