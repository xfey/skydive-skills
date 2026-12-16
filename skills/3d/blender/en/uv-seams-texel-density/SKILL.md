---
name: blender-uv-seams-texel-density
title: "UV seams, Average Islands Scale and packing margins"
description: "Choose an unwrap method, equalize texel density and convert pixel margins into UV fractions."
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

# UV seams, Average Islands Scale and packing margins

Seams define where the UV surface opens. Unwrapping determines distortion, averaging adjusts relative density and packing places the islands.

- Apply **Ctrl+A → Scale** in Object Mode. In Edit Mode select edges and use **Ctrl+E → Mark Seam** or **F3**. Split closed regions and add a lengthwise cut to open tubular surfaces.

- Select faces and press **U**. Try **Unwrap Conformal** for regular grids or **Unwrap Angle Based** for irregular curvature. **Unwrap Minimum Stretch** iteratively reduces distortion.

- Preview a generated **UV Grid** through **Image Texture → Base Color**. Rectangles indicate stretch. Different square sizes indicate unequal density.

![Seam layout · Rear cut + rims · Strip and two caps](./assets/setup-uvcut.svg)

- In the UV Editor press **A** to select all islands. Use `UV → Average Islands Scale` so equal surface lengths occupy comparable UV lengths.

- Use `UV → Pack Islands` or search **Pack Islands** with **F3** in the UV Editor. In **F9** choose **Margin Method → Fraction**. Start at **0.00390625** for an 8 px margin at 2048 px (8 ÷ 2048).

- Packing can rescale the whole set. For a fixed target of **512 px/m**, a 1 m edge should span **0.25 UV** on this map. Scale the set together and repack with **Scale** disabled if it fits.

![Checker comparison · Mismatched scale · Equal texels per metre](./assets/result-density.svg)
