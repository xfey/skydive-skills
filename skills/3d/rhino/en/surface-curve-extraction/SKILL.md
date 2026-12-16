---
name: rhino-surface-curve-extraction
title: "Intersection curves, boundaries and isocurves"
description: "Derive curves from shared geometry, trim boundaries, UV parameters or two views."
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: en
os: [macos, windows]
tags: ["Intersect", "IntersectTwoSets", "DupEdge", "DupBorder", "ExtractIsocurve", "Crv2View"]
sources:
  - title: "McNeel · Rhino 8 · Intersect"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/intersect.htm"
  - title: "McNeel · Rhino 8 · DupEdge"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/dupedge.htm"
  - title: "McNeel · Rhino 8 · DupBorder"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/dupborder.htm"
  - title: "McNeel · Rhino 8 · ExtractIsocurve"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/extractisocurve.htm"
  - title: "McNeel · Rhino 8 · Crv2View"
    url: "https://docs.mcneel.com/rhino/8/help/en-us/commands/crv2view.htm"
---

# Intersection curves, boundaries and isocurves

In **Curve → Curve From Objects**, choose by what the new curve must follow.

- **Intersection** (`_Intersect`) computes common points or curves. Use `_IntersectTwoSets` to exclude intersections within either group.

- **Duplicate Edge** (`_DupEdge`) copies selected edges including internal seams. **Duplicate Border** (`_DupBorder`) traces free borders, including openings.

![Intersection curves, boundaries and isocurves · DupEdge / DupBorder / ExtractIsocurve](./assets/controls.svg)

- **Extract Isocurve** (`_ExtractIsocurve`) picks a U or V trace. Use **Toggle** to swap direction or **IgnoreTrims** for the underlying span.

- For **Curve → Curve From 2 Views** (`_Crv2View`), draw planar profiles in Top and Front with matching X extents. Rhino intersects their extrusions. Multiple crossings can yield ambiguous branches.
