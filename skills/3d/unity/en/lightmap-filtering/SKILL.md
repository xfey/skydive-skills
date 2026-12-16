---
name: unity-lightmap-filtering
title: "Lightmap samples, filtering and exposure preview"
description: "Identify direct, indirect and ambient occlusion noise before smoothing baked detail."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Lightmaps", "Filtering", "Denoiser", "Exposure"]
sources:
  - title: "Unity 6 · Lightmapping settings in the Lighting Settings Asset reference"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/Lightmaps-reference.html"
  - title: "Unity 6 · Lighting window reference"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/lighting-window.html"
---

# Lightmap samples, filtering and exposure preview

**Lighting → Scene → Lightmapping Settings → Filtering**

Identify direct, indirect and ambient occlusion noise before smoothing baked detail.

- In **Window → Rendering → Lighting**, select the scene's settings asset. Compare the same atlas region across bakes.

- Raise **Direct Samples** for noisy penumbras, **Indirect Samples** for mottled bounced light and **Environment Samples** for noisy sky lighting.

- **None** reveals raw convergence. **Auto** chooses filtering automatically. **Advanced** exposes separate Direct, Indirect and Ambient Occlusion controls.

![None Raw noise · Filter Smoothed signal · Exposure Preview only](./assets/controls.svg)

- Select a supported **Denoiser**. Gaussian radius trades fine shadows for smoothness. À-Trous filtering can better preserve boundaries.

- Double-click an atlas under **Baked Lightmaps** to open its preview. Raise **Exposure** to inspect dark texels. This display adjustment leaves baked values unchanged.

- If seams stay fixed as samples rise, inspect UV overlap and chart padding. Increasing blur can spread neighboring chart colors farther.
