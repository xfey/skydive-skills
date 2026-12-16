---
name: rhino-shrinkwrap-mesh
title: "ShrinkWrap resolution, offset and watertight output"
description: "Wrap fragmented geometry into a printable mesh while controlling feature loss."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["ShrinkWrap", "ShowEdges", "QuadRemesh", "Watertight Mesh", "3D printing"]
sources:
  - title: "McNeel · Rhino 8 · ShrinkWrap"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/shrinkwrap.htm"
  - title: "McNeel · Rhino 8 · ShowEdges"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/showedges.htm"
  - title: "McNeel · Rhino 8 · QuadReMesh"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/quadremesh.htm"
---

# ShrinkWrap resolution, offset and watertight output

Rhino 8 **Mesh → Shrink Wrap** (`_ShrinkWrap`) samples an envelope around surfaces, meshes, SubDs or points. Nearby separate parts can fuse.

- Reduce **Target Edge Length** to resolve small openings and narrow webs. Use **Preview**, **Draw mesh wires** and **Hide input objects** to see the actual sampled boundary.

- Positive **Offset** expands the skin by model distance. Negative values contract it. **Fill holes in input objects** closes openings before wrapping, including potentially intentional ones.

![ShrinkWrap resolution, offset and watertight output · Input / ShrinkWrap / QuadRemesh](./assets/controls.svg)

- **Smoothing iterations** soften small surface variation. Raising **Polygon Optimization** reduces triangles and increases edge length variation. For point clouds use **Inflate Vertices and Points** to wrap samples.

- Inspect naked and non-manifold edges with **Show Edges** (`_ShowEdges`). A closed print mesh can remain triangulated. Use **Quad Remesh** (`_QuadRemesh`) if later edits require organized loops.
