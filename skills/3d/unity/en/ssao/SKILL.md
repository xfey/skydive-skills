---
name: unity-ssao
title: "SSAO inputs, radius and sample cost"
description: "Choose normal inputs and trade contact detail against resolution, samples and blur cost."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["URP", "SSAO", "Depth Normals", "Downsample"]
sources:
  - title: "Unity 6 · Add a Screen Space Ambient Occlusion Renderer Feature to a URP Renderer"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/urp/add-ssao-renderer-feature-to-renderer.html"
  - title: "Unity 6 · Configure screen space ambient occlusion in URP"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/urp/ssao-renderer-feature-reference.html"
---

# SSAO inputs, radius and sample cost

**Universal Renderer Data → Add Renderer Feature → Screen Space Ambient Occlusion**

Choose normal inputs and trade contact detail against resolution, samples and blur cost.

- Toggle the feature on the active renderer to compare a fixed camera view.

- **Source → Depth Normals** reads surface normals and can require a prepass. **Depth** reconstructs them using **Normal Quality**.

- Increase **Radius** to reach farther neighbors. Large screen footprints cost more, especially close to the camera.

![Low 4 samples · Medium 8 samples · High 12 samples](./assets/controls.svg)

- **Intensity** strengthens darkening. **Direct Lighting Strength** extends occlusion into direct lighting, with zero preserving direct light.

- **Samples** Low, Medium and High use 4, 8 and 12 samples per pixel respectively. Compare fine corners before increasing blur.

- **Downsample** halves width and height for the occlusion calculation. Check thin silhouettes against the full-resolution result in Game view.
