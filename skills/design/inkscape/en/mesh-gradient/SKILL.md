---
name: inkscape-mesh-gradient
title: "Mesh patches and corner color"
description: "Shape local color transitions with a lattice of curved patches."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Mesh Tool", "Mesh gradient", "Coons", "Bicubic"]
sources:
  - title: "Inkscape · Guide · Creating a Mesh Gradient"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/creating-a-mesh-gradient.html"
  - title: "Inkscape · 1.4.2 source · mesh-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/mesh-tool.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Mesh patches and corner color

Shape local color transitions with a lattice of curved patches.

1. Select a shape and choose the **Mesh Tool** in the toolbox. Choose fill or stroke, rectangular or conical mesh, and starting rows and columns.

2. Create the mesh on the object. Select corner nodes and click palette colors. Adjacent patches share the same corner color.

![Mesh patches and corner color · Corner colors · Curved edge · Subdivision](./assets/controls.svg)

3. Move nodes to redistribute color. Pull edge handles to curve a patch boundary. Double-click an edge to subdivide where finer control is needed.

4. Compare **Coons** and **Bicubic** smoothing at patch boundaries. For viewers without mesh support, export a PNG rendering alongside the editable SVG.
