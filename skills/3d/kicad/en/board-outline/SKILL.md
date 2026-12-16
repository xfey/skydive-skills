---
name: kicad-board-outline
title: "Closed Edge.Cuts outlines and imported cutouts"
description: "Build a valid board contour from native shapes or mechanical DXF and SVG data."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["PCB Editor", "Edge.Cuts", "Board Outline", "DXF", "Cutouts"]
sources:
  - title: "KiCad 9.0 · PCB Editor · Board outlines (Edge Cuts)"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#board-outlines"
  - title: "KiCad 9.0 · PCB Editor · Importing vector graphics"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#importing_vector_graphics"
  - title: "KiCad 9.0 · PCB Editor · Cleaning up graphics"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#cleaning_up_graphics"
---

# Closed Edge.Cuts outlines and imported cutouts

Activate **Edge.Cuts** in the PCB Editor and draw lines, arcs, rectangles or circles. The shape centerline defines the machined contour.

- **File → Import → Graphics** with **⌘⇧F** (**Ctrl+Shift+F** on Windows/Linux) loads DXF or SVG. Set units, scale and destination layer before positioning.

- **Closed loops** need coincident endpoints. A visually thick stroke can conceal a gap. Inspect endpoints with **E** and remove duplicate or intersecting edges.

![Open endpoint · Closed contour · Internal cutout](./assets/controls.svg)

- **Internal loops** define through-cutouts. Keep dimensions and construction lines on documentation layers so they cannot become extra board edges.

- **Tools → Cleanup Graphics** can repair small discontinuities. Review proposed joins, then run DRC and inspect the cutouts in the 3D Viewer.
