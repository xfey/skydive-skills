---
name: blender-mirror-array-curve
title: "Mirror, Array and Curve origins, spacing and deform axes"
description: "Align local axes and use the mirrored bounds to space copies before deforming them along a spline."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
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
  - title: "Blender 5.0 · Array Modifier"
    url: "https://docs.blender.org/manual/en/5.0/modeling/modifiers/generate/array.html"
  - title: "Blender 5.0 · Array (Legacy) Modifier"
    url: "https://docs.blender.org/manual/en/5.0/modeling/modifiers/generate/array_legacy.html"
---

# Mirror, Array and Curve origins, spacing and deform axes

In 4.5 stack Mirror → Array → Curve. In 5.0 choose **Array (Legacy)** for the same Fit Curve controls. The new Array offers a separate Curve shape.

- Place the mesh and Bézier curve origins together. Apply rotation and scale to both with **Ctrl+A**. Put the first curve point at the common origin and aim its tangent along +X.

- In `Modifiers → Add Modifier → Mirror` enable **Y** for a seam at local Y = 0. **Merge** welds nearby pairs. **Clipping** constrains vertices at the plane while editing.

- Add **Array** next. **Relative Offset X = 1.05** gives a gap of **0.05 × evaluated X width**. For fixed spacing use **Constant Offset** alone. Choose **Fit Type → Fit Curve** and set the path.

![Local axes · Mirror / Y · Array / X × 1.05 · Curve / +X](./assets/setup-stack.svg)

- Add **Curve** last, choose the same curve object and **Deform Axis → X** (positive). Fit Curve determines count. The last modifier bends the geometry.

- Deformation moves existing vertices. Add transverse loops with **Ctrl+R** in Edit Mode to resolve tight bends.

- For a sideways offset check the origins and local Y position. If the path twists, select the curve points in Edit Mode and use **Option+T** (Windows **Alt+T**) to clear tilt.

![Repeated module · Straight array · After deformation](./assets/result-bend.svg)
