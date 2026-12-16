---
name: rhino-subd-edge-loops
title: "InsertEdge, Slide and bevel support loops"
description: "Place new loops and adjust edge spacing with proportional or absolute offsets."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["InsertEdge", "Slide", "Bevel"]
sources:
  - title: "McNeel · Rhino 8 · InsertEdge"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/insertedge.htm"
  - title: "McNeel · Rhino 8 · Slide"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/slide.htm"
  - title: "McNeel · Rhino 8 · Bevel"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/bevel.htm"
  - title: "McNeel · Rhino 8 · Crease"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/crease.htm"
---

# InsertEdge, Slide and bevel support loops

On SubD and mesh objects, a loop follows successive edges. A ring crosses faces via opposite edges.

- In **SubD → Insert Edge** (`_InsertEdge`), **Loop** inserts beside the selection, **BothSides** inserts on each side and **Ring** crosses the ring. **Range** limits the affected section.

- **Proportional** 0.5 halves each crossing edge regardless of length. **Absolute** uses one model distance. Short crossing edges limit the available offset.

![InsertEdge, Slide and bevel support loops · InsertEdge / Slide / Bevel](./assets/controls.svg)

- Use **Edit Tools → Slide** (`_Slide`) to redistribute existing vertices along neighboring edges. Double-click an edge for a loop. Arrows show the positive direction for a typed amount.

- **Bevel** (`_Bevel`) replaces an edge with a strip. Increase **Segments** for rounding. **Straightness** 0 is roundest and 1 flat. **KeepCreases** controls existing SubD sharpness.
