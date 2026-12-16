---
name: blender-uv-seams-texel-density
title: "Unwrap a canister at consistent texel density"
description: "Cut a cylinder into a side strip and caps, average island scale and pack with a resolution-based margin."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["UV unwrapping", "seams", "texel density", "Pack Islands"]
sources:
  - title: "Blender 4.5 · Seams"
    url: "https://docs.blender.org/manual/en/4.5/modeling/meshes/uv/unwrapping/seams.html"
  - title: "Blender 4.5 · UV Operators"
    url: "https://docs.blender.org/manual/en/4.5/modeling/meshes/editing/uv.html"
  - title: "Blender 4.5 · Editing UVs"
    url: "https://docs.blender.org/manual/en/4.5/modeling/meshes/uv/editing.html"
  - title: "Blender 5.0 · UV Operators"
    url: "https://docs.blender.org/manual/en/5.0/modeling/meshes/editing/uv.html"
  - title: "Blender Guru · How to Texture in Blender"
    url: "https://www.blenderguru.com/posts/how-to-texture-in-blender-full-course"
---

# Unwrap a canister at consistent texel density

A label needs a continuous front. Put the lengthwise seam behind the canister and cut around both caps.

1. Apply scale with **Ctrl+A → Scale**. In Edit Mode select the two rim loops plus a single rear edge chain joining them. Use **Ctrl+E → Mark Seam**.
2. Select all faces. Use **U → Unwrap Conformal** for the regular cylinder, or **F3** and search the operator. Inspect the strip and two disks in the UV Editor.
3. Create a **2048 × 2048 UV Grid** image and connect it via **Image Texture → Base Color**. In Material Preview compare square size on the side and ends.

![Seam layout · Rear cut + rims · Strip and two caps](./assets/setup-uvcut.svg)

4. Select all islands in the UV Editor. Use `UV → Average Islands Scale` so equal surface lengths occupy comparable UV lengths.
5. Run `UV → Pack Islands`. In **F9** choose **Margin Method → Fraction**. Start at **0.00390625** for an 8 px margin at 2048 px (8 ÷ 2048).
6. Packing can rescale the whole set. For a fixed target of **512 px/m**, a 1 m edge should span **0.25 UV** on this map. Scale the set together and repack with **Scale** disabled if it fits.

![Checker comparison · Mismatched scale · Equal texels per metre](./assets/result-density.svg)
