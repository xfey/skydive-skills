---
name: unity-texture-color-mips
title: "Texture color space, alpha and mip filtering"
description: "Preserve linear mask values, reduce edge fringes and control sampling at a distance."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Texture Importer", "sRGB", "Mipmaps", "Alpha"]
sources:
  - title: "Unity 6 · Default texture Import Settings window reference"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/texture-type-default.html"
  - title: "Unity 6 · Mipmaps"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/texture-mipmaps-introduction.html"
---

# Texture color space, alpha and mip filtering

**Project → Texture → Inspector → Texture Type → Default**

Preserve linear mask values, reduce edge fringes and control sampling at a distance.

- Enable **sRGB (Color Texture)** for ordinary color images. Linear projects decode sampled RGB into linear light.

- Disable sRGB for packed metallic, roughness or occlusion data. A stored 0.5 would otherwise decode to about 0.214 in linear space.

- Use **Normal map** for tangent normals. In Default, **Alpha Source → Input Texture Alpha** preserves source alpha independently of RGB decoding.

![sRGB 0.5 → 0.214 · Linear 0.5 → 0.5 · Mipmaps 1024 → 512 → 256](./assets/controls.svg)

- **Alpha Is Transparency** dilates edge colors into transparent texels to reduce filtering fringes. Avoid it when hidden RGB carries data.

- **Generate Mipmaps** halves both dimensions per level. A full square chain adds about one third in storage and reduces distant shimmer.

- **Trilinear** blends adjacent levels. Raise **Aniso Level** for grazing angles where supported. Click **Apply** to rebuild the preview.
