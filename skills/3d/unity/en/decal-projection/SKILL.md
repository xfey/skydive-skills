---
name: unity-decal-projection
title: "Decal Renderer Feature and projector bounds"
description: "Control where a decal lands and separate projector dimensions from texture cropping."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["URP", "Decal Projector", "DBuffer", "UV"]
sources:
  - title: "Unity 6 · Create a decal via a Decal Renderer Feature in URP"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/urp/renderer-feature-decal-create.html"
  - title: "Unity 6 · Decal Projector component reference for URP"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/urp/renderer-feature-decal-projector-reference.html"
---

# Decal Renderer Feature and projector bounds

**Universal Renderer Data → Add Renderer Feature → Decal**

Control where a decal lands and separate projector dimensions from texture cropping.

- Use **Automatic** to let URP select a technique. DBuffer needs a depth-normal prepass. Screen Space reconstructs normals from depth.

- Create a Material and choose **Shader Graphs/Decal**. Assign **Base Map** with alpha for the footprint and a normal map for surface detail.

- Select the projector object and choose **Inspector → Add Component → Decal Projector**. Assign the material.

![Depth Receiver range · Scale Resize image · Crop Trim UVs](./assets/controls.svg)

- Rotate the arrow toward an opaque receiver. **Width** and **Height** frame the image. Reduce **Projection Depth** to exclude surfaces behind it.

- Use **Scale** handles to resize the image with the box. **Crop** adjusts the bounds while preserving texture scale through UV changes.

- **Draw Distance** limits range and **Start Fade** sets the fraction where fading starts. Renderer-wide distance can cap the result.
