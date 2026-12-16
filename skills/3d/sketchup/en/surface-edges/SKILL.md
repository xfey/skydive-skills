---
name: sketchup-surface-edges
title: "Hidden, softened and smoothed edges"
description: "Control crease visibility, surface selection and normal interpolation independently."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Soften Edges", "Smooth Normals", "Eraser", "Hidden Geometry"]
sources:
  - title: "SketchUp · Softening, Smoothing, and Hiding Geometry"
    url: "https://help.sketchup.com/en/sketchup/softening-smoothing-and-hiding-geometry"
  - title: "SketchUp · Introducing Drawing Basics and Concepts"
    url: "https://help.sketchup.com/en/sketchup/introducing-drawing-basics-and-concepts"
  - title: "SketchUp · Quick Reference Cards"
    url: "https://help.sketchup.com/en/quick-reference-cards"
---

# Hidden, softened and smoothed edges

**Tools → Eraser** (`E`) normally deletes edges and can remove the faces they bound. Use **Shift** with the Eraser to hide a line while preserving the faces and their separate selection.

- Tap **⌥** (Windows **Ctrl**) to soften and smooth with the Eraser. A soft edge joins facets into a selectable surface. Smoothing blends the shading across that edge.

- Turn on **View → Hidden Geometry** to see individual facets. Use Eraser’s unsoften mode on those edges. The 2026 Mac reference card lists **⇧⌥** (Windows **Alt**). Builds showing **⌘** for this mode use that key instead. For a hidden line use right-click → **Unhide**.

![Hide  ·  separate facets · Soften  ·  one surface](./assets/controls.svg)

- For a selection, right-click → **Soften/Smooth Edges** or open **Window → Soften Edges** (Windows **Window → Default Tray → Soften Edges**).

- Raise **Angle between normals** to include sharper joins. A 20° threshold can smooth a 15° facet transition while keeping a 90° corner crisp.

- Clear **Smooth normals** to keep faceted shading. **Soften coplanar** includes flat subdivisions. Show hidden geometry to edit those subdivisions again.
