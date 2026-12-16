---
name: unity-progressive-lightmaps
title: "Progressive GPU baking and texel density"
description: "Allocate lightmap area per renderer and distinguish atlas pressure from sampling noise."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Lighting Settings", "Progressive GPU", "Lightmap Resolution", "Texels"]
sources:
  - title: "Unity 6 · Lightmapping settings in the Lighting Settings Asset reference"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/Lightmaps-reference.html"
  - title: "Unity 6 · Optimize baking"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/GPUProgressiveLightmapper.html"
---

# Progressive GPU baking and texel density

**Window → Rendering → Lighting → Scene**

Allocate lightmap area per renderer and distinguish atlas pressure from sampling noise.

- Create or assign a **Lighting Settings** asset. Enable **Baked Global Illumination** and choose **Lightmapper → Progressive GPU** on supported hardware.

- For static geometry enable **Mesh Renderer → Contribute Global Illumination** and set **Receive Global Illumination → Lightmaps**.

- **Lightmap Resolution** is texels per world unit. A 3-unit span at 20 texels/unit targets about 60 texels before packing.

![10 texels × 3 30 texels · 20 texels × 3 60 texels · Area ≈ 4×](./assets/controls.svg)

- **Scale In Lightmap** multiplies local linear density. Doubling density roughly quadruples area. Lower it on surfaces with little lighting detail.

- **Max Lightmap Size** caps each atlas edge. Larger atlases can reduce atlas count but increase peak memory. Reduce density first if GPU memory runs short.

- Choose **Generate Lighting** and inspect **Baked Lightmaps** for atlas fill. Increasing samples reduces noise without increasing chart resolution.
