---
name: rhino-surface-blends
title: "BlendSrf continuity, bulge and section alignment"
description: "Bridge two surface edges with independent continuity and editable shape curves."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["BlendSrf", "Zebra", "End influence", "Add Shapes"]
sources:
  - title: "McNeel · Rhino 8 · BlendSrf"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/blendsrf.htm"
  - title: "McNeel · Rhino 8 · Zebra"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/zebra.htm"
---

# BlendSrf continuity, bulge and section alignment

**Surface → Blend Surface** (`_BlendSrf`) fills a gap with a new surface. Pick the two edges close to corresponding ends.

- Use **ChainEdges** for a multi-edge side. For closed sides align seam points and **Flip** mismatched directions before accepting.

- Set G0 Position, G1 Tangency, G2 Curvature, G3 or G4 per side. Sliders adjust end influence. **Lock** links the two slider changes while retaining their relationship.

![BlendSrf continuity, bulge and section alignment · End influence / Add Shapes](./assets/controls.svg)

- Use **Add Shapes** at a difficult bend. Shift-drag for symmetry or ⌥-drag (Windows Alt-drag) to adjust the section angle to the edge. **Planar sections** keeps shapes planar and parallel to a chosen direction.

- **Interior shapes** includes intermediate shapes along the edge. Inspect the full transition with **Zebra** (`_Zebra`), especially between manual sections.
