---
name: rhino-edge-diagnostics
title: "Naked edges, non-manifold junctions and closed solids"
description: "Distinguish invalid geometry from open boundaries and choose a repair by edge incidence."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["Check", "SelBadObjects", "SelOpenPolysrf", "ShowEdges", "Cap", "Join", "JoinEdge", "Naked edges", "Non-manifold edges"]
sources:
  - title: "McNeel · Rhino 8 · ShowEdges"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/showedges.htm"
  - title: "McNeel · Rhino 8 · JoinEdge"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/joinedge.htm"
  - title: "McNeel · Rhino 8 · Join"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/join.htm"
  - title: "McNeel · Rhino 8 · Cap"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/cap.htm"
  - title: "McNeel · Rhino 8 · Selection commands"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/selection_commands.htm"
  - title: "McNeel · Rhino 8 · Check"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/check.htm"
---

# Naked edges, non-manifold junctions and closed solids

A valid open surface can pass **Check** (`_Check`). Closure and geometry validity are separate tests.

- Use `_SelBadObjects` for objects that fail validation and `_SelOpenPolysrf` to isolate open polysurfaces. **Analyze → Edge Tools → Show Edges** (`_ShowEdges`) locates the actual seams.

- Select **Naked edges** for free boundaries. Use **Zoom → Next** to step through gaps. **Non-manifold edges** have more than two incident faces. Remove internal or duplicate faces there.

![Naked edges, non-manifold junctions and closed solids · Naked / Manifold seam / Non-manifold](./assets/controls.svg)

- Use **Cap Planar Holes** (`_Cap`) for a closed planar rim. Refit or retrim mismatched faces and **Join** (`_Join`) within tolerance. Repeat edge analysis on the resulting body.

- **Join 2 Naked Edges** (`_JoinEdge`) forces an edge relationship across a gap. The gap itself remains and can disrupt later intersections, even if those edges disappear from the naked-edge display.
