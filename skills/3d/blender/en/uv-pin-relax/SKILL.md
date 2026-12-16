---
name: blender-uv-pin-relax
title: "UV pinning, live unwrap and stretch minimization"
description: "Anchor UV coordinates during re-unwrapping and redistribute interior distortion without moving the boundary."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["UV Editor", "Pin", "Live Unwrap", "Minimize Stretch"]
sources:
  - title: "Blender 4.5 · Editing UVs"
    url: "https://docs.blender.org/manual/en/4.5/modeling/meshes/uv/editing.html"
  - title: "Blender 4.5 · UV Operators"
    url: "https://docs.blender.org/manual/en/4.5/modeling/meshes/editing/uv.html"
---

# UV pinning, live unwrap and stretch minimization

Pins constrain an unwrap solve. They can still be moved directly with transform tools.

- Select mesh faces in Edit Mode. In the UV Editor disable **UV Sync Selection** to edit separate UV corners on opposite sides of a seam.

- Select two separated UVs and press **P** or **UV → Pin**. Their positions establish an anchor span. Pinning a single point still allows rotation around it.

- Enable **UV → Live Unwrap**. Move a pinned point with **G** to recalculate the free UVs during the transform. Excess anchors can concentrate distortion.

![Fixed anchors and free interior UVs](./assets/controls.svg)

- Select the island and use **F3 → Minimize Stretch**. Increase iterations gradually and adjust **Blend** toward the original UVs if the correction is excessive.

- Use **Option+P** (Windows **Alt+P**) to unpin selected UVs. In **Pack Islands** choose a pin locking option separately if placement must survive packing.
