---
name: blender-hair-curves-groom
title: "Hair Curves attachment, grooming and interpolation"
description: "Edit sparse guides in Sculpt Mode and generate denser clumps with surface-aware modifiers."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Hair Curves", "Empty Hair", "Interpolate Hair Curves", "Clump Hair Curves"]
sources:
  - title: "Blender 4.5 · Curve Primitives"
    url: "https://docs.blender.org/manual/en/4.5/modeling/curves_new/primitives.html"
  - title: "Blender 4.5 · Introduction"
    url: "https://docs.blender.org/manual/en/4.5/sculpt_paint/curves_sculpting/introduction.html"
  - title: "Blender 4.5 · Interpolate Hair Curves"
    url: "https://docs.blender.org/manual/en/4.5/modeling/geometry_nodes/hair/generation/interpolate_hair_curves.html"
  - title: "Blender 4.5 · Clump Hair Curves"
    url: "https://docs.blender.org/manual/en/4.5/modeling/geometry_nodes/hair/guides/clump_hair_curves.html"
---

# Hair Curves attachment, grooming and interpolation

Hair roots use surface UV coordinates. Overlapping islands can attach roots to the wrong surface after deformation.

- Select a UV-mapped mesh in Object Mode. **Shift+A → Curve → Empty Hair** assigns the surface, parents the curves and adds surface deformation.

- Select the curves, enter **Sculpt Mode** and use **Add** for guides, **Density** for root spacing and **Comb** for direction. **1 / 2** switch between point and curve selection.

- Search **Add Modifier → Interpolate Hair Curves**. Assign **Surface** and **Surface UV Map**. Raise Density for generated strands while keeping editable guides sparse.

![Guide density and clumping](./assets/controls.svg)

- When interpolating before **Deform Curves on Surface**, enable **Surface Rest Position**. Add **Clump Hair Curves** after interpolation to group generated strands.

- In Sculpt Mode use **Curves → Snap to Deformed Surface** for unchanged topology. After topology changes use **Snap to Nearest Surface** to rebuild root placement.
