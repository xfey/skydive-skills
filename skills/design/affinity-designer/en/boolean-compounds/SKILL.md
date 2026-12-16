---
name: affinity-designer-boolean-compounds
title: "Live compounds and Boolean division"
description: "Keep Boolean operands editable or split overlaps into independent pieces."
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: en
os: [macos, windows]
tags: ["Add", "Subtract", "Intersect", "Xor", "Divide", "Create Compound"]
sources:
  - title: "Affinity Designer 2 · Creating compounds"
    url: "https://affinity.help/designer2/en-US.lproj/pages/ObjectControl/compound.html"
  - title: "Affinity Designer 2 · Joining objects with Booleans"
    url: "https://affinity.help/designer2/en-US.lproj/pages/ObjectControl/join.html"
  - title: "Affinity Designer 2 · Cutting objects"
    url: "https://affinity.help/designer2/en-US.lproj/pages/ObjectControl/cutting.html"
---

# Live compounds and Boolean division

Keep Boolean operands editable or split overlaps into independent pieces.

1. Select overlapping objects and **⌥-click** (**Alt+click**) **Add**, **Subtract**, **Intersect** or **Xor** on the toolbar. Alternatively **Layer > Create Compound** starts every operand in Add mode.

2. **Add** unites areas. **Subtract** cuts the lower shape with those above it. **Intersect** keeps only the common area. **Xor** clears the overlap of two shapes. The lowest object supplies the initial style.

![Live compounds and Boolean division · Add · Subtract · Intersect](./assets/controls.svg)

3. Expand the compound in **Layers**, edit a child or click its mode icon to change the operation. Drag another shape into the compound to add it. **Layer > Release Compound** restores separate objects.

4. Without the modifier, **Layer > Geometry** operations are permanent. **Divide** splits regions into objects, with the upper color at intersections. Holding **⌥** (**Alt**) during Divide retains split cutting curves. Divide has no live compound mode.
