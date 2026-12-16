---
name: blender-mirror-array-curve
title: "Bend a mirrored tread array along a curve"
description: "Align origins and deformation axes so a single half-tread drives a complete curved walkway."
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Mirror", "Array", "Curve", "Fit Curve", "modifiers"]
sources:
  - title: "Blender 4.5 · Mirror Modifier"
    url: "https://docs.blender.org/manual/en/4.5/modeling/modifiers/generate/mirror.html"
  - title: "Blender 4.5 · Array Modifier"
    url: "https://docs.blender.org/manual/en/4.5/modeling/modifiers/generate/array.html"
  - title: "Blender 4.5 · Curve Modifier"
    url: "https://docs.blender.org/manual/en/4.5/modeling/modifiers/deform/curve.html"
---

# Bend a mirrored tread array along a curve

Build the module along local +X. Mirror across Y to complete its width before repeating it along the path.

1. Place the mesh and Bézier curve origins together. Apply rotation and scale to both with **Ctrl+A**. Put the first curve point at the common origin and aim its tangent along +X.
2. In Edit Mode make the half-tread span **X = 0…0.30 m**, with an open center edge at **Y = 0**. In `Add Modifier → Mirror` enable **Y** only, **Merge** and **Clipping**.
3. Add **Array** second. Set **Relative Offset** to **(1.05, 0, 0)** for a 15 mm gap. Set **Fit Type → Fit Curve** and pick the path.

![Local axes · Mirror / Y · Array / X × 1.05 · Curve / +X](./assets/setup-stack.svg)

4. Add **Curve** last, choose the same curve object and **Deform Axis → X** (positive). Fit Curve determines count. The last modifier bends the geometry.
5. Add two or three transverse cuts with **Ctrl+R** in the source if long treads bridge a tight bend. Each cut supplies another row of vertices for deformation.
6. For a sideways offset check the origins and local Y position. If the path twists, select the curve points in Edit Mode and use **Option+T** (Windows **Alt+T**) to clear tilt.

![Repeated module · Straight array · After deformation](./assets/result-bend.svg)
