---
name: blender-shape-keys-drivers
title: "Relative shape keys, morph masks and rotation drivers"
description: "Blend vertex offsets relative to a reference shape and drive a corrective key over a joint angle range."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Shape Keys", "Morph Targets", "Relative", "Drivers"]
sources:
  - title: "Blender 4.5 · Shape Keys Panel"
    url: "https://docs.blender.org/manual/en/4.5/animation/shape_keys/shape_keys_panel.html"
  - title: "Blender 4.5 · Workflow"
    url: "https://docs.blender.org/manual/en/4.5/animation/shape_keys/workflow.html"
  - title: "Blender 4.5 · Drivers Panel"
    url: "https://docs.blender.org/manual/en/4.5/animation/drivers/drivers_panel.html"
---

# Relative shape keys, morph masks and rotation drivers

Relative keys store shapes with matching vertex order. Their weighted differences from the reference add together before armature deformation.

- Select the mesh in Object Mode. In **Object Data Properties → Shape Keys** click **+** for Basis and **+** again for a new key. Keep **Relative** enabled.

- Select the new key and edit vertex positions with **Tab**. Return to Object Mode and set **Value** to **0.5** for half the offset from **Relative To**.

- Choose a **Vertex Group** to multiply influence per vertex. **New Shape from Mix** captures the current blend. Reset the original sliders before evaluating the snapshot at 1.

![Joint angle to shape contribution](./assets/controls.svg)

- Hover Value and press **Ctrl+D**. Set a **Transform Channel** variable `r` to the armature, pose bone, local rotation axis and **Local Space**. For positive 0…90° use `min(max(r / (pi/2), 0), 1)`.

- For time-ordered shapes disable **Relative** and animate **Evaluation Time** instead. Absolute keys interpolate a sequence with one time control.
