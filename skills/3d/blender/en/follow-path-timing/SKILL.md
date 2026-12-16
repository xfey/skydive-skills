---
name: blender-follow-path-timing
title: "Follow Path timing, fixed position and axis alignment"
description: "Drive travel with curve evaluation time or an independent offset factor and align the forward axis."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Follow Path", "Offset Factor", "Path Animation", "Follow Curve"]
sources:
  - title: "Blender 4.5 · Follow Path Constraint"
    url: "https://docs.blender.org/manual/en/4.5/animation/constraints/relationship/follow_path.html"
  - title: "Blender 4.5 · Path Animation"
    url: "https://docs.blender.org/manual/en/4.5/modeling/curves/properties/path_animation.html"
---

# Follow Path timing, fixed position and axis alignment

A single curve can provide shared timing or independent normalized positions for each constrained object.

- Select the moving object. Choose **Object Constraints → Add Object Constraint → Follow Path** and set **Target** to a curve. Use **Option+G** (Windows **Alt+G**) to clear unwanted location offset.

- With **Fixed Position** off, use **Animate Path** and set **Curve Data → Path Animation → Frames**. **Offset** shifts timing in frames. Editing **Evaluation Time** affects all followers using the curve clock.

- For individual control enable **Fixed Position**. Hover **Offset Factor** and press **I** at **0** and **1** on different frames. Set **T → Linear** in the Graph Editor for constant factor change.

![Position on an open spline](./assets/controls.svg)

- Enable **Follow Curve** and choose different forward and up axes. For a camera use **−Z** forward and **Y** up. Clear pre-existing rotation with **Option+R** (Windows **Alt+R**) if it offsets alignment.

- For unexpected banking edit the path, select control points and clear tilt with **Option+T** (Windows **Alt+T**). Use **Ctrl+T** to adjust tilt locally.
