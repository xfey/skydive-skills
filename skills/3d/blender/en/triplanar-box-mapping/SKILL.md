---
name: blender-triplanar-box-mapping
title: "Triplanar stone with Box projection"
description: "Share object-space mapping across color and height maps and blend the three projection axes."
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["triplanar", "Box projection", "Image Texture", "Mapping", "Bump"]
sources:
  - title: "Blender 4.5 · Image Texture Node"
    url: "https://docs.blender.org/manual/en/4.5/render/shader_nodes/textures/image.html"
  - title: "Blender 4.5 · Mapping Node"
    url: "https://docs.blender.org/manual/en/4.5/render/shader_nodes/vector/mapping.html"
  - title: "Blender Guru · How to Texture in Blender"
    url: "https://www.blenderguru.com/posts/how-to-texture-in-blender-full-course"
---

# Triplanar stone with Box projection

Tileable rock works on an irregular mesh without UVs. Use a grayscale height map for relief across projection boundaries.

1. Apply scale to the rock. In the Shader Editor add **Texture Coordinate**, **Mapping** and **Image Texture** with **Shift+A**.
2. Wire **Object → Mapping · Vector → Image Texture · Vector**. Keep Mapping type **Point**, scale **(2, 2, 2)** for two repeats per local unit.
3. Load albedo, choose **Projection → Box**, **Extension → Repeat** and wire Color to **Principled BSDF · Base Color**.

![Three projections · XY · top · XZ + YZ · sides](./assets/setup-box.svg)

4. Raise **Blend** from **0** to **0.2–0.35** while viewing a diagonal face. Reduce it if details double along a ridge.
5. Duplicate the texture, load height as **Non-Color** and reuse the same Mapping output. Connect **Color → Bump · Height → Normal** on the BSDF. Start at **Distance 0.002 m**.
6. For a continuous pattern across separate slabs choose one Empty in **Texture Coordinate** on all slabs. Moving the Empty then moves the shared projection.

![Shared coordinates · Vector · Base Color · Bump · Height](./assets/result-net.svg)
