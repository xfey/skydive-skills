---
name: unity-volume-blending
title: "Global and Local Volume blending in URP"
description: "Resolve post-processing overrides by camera mask, distance, weight and priority."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Volume Profile", "Blend Distance", "Weight", "Priority"]
sources:
  - title: "Unity 6 · Volume component reference for URP"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/urp/volume-component-reference.html"
  - title: "Unity 6 · Set up a volume in URP"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/urp/set-up-a-volume.html"
---

# Global and Local Volume blending in URP

**GameObject → Volume → Global Volume**

Resolve post-processing overrides by camera mask, distance, weight and priority.

- On the URP Camera enable **Rendering → Post Processing**. Include the Volume object's layer in **Environment → Volume Mask**.

- In **Volume → Profile** choose **New** or an asset. Use **Add Override → Post-processing → Bloom** and tick individual fields such as Intensity.

- **Global** contributes everywhere. Use **GameObject → Volume → Box Volume** for **Local** mode. Size the Box Collider and keep Is Trigger enabled.

![Global Baseline · Local Blend outside · Priority Higher last](./assets/controls.svg)

- **Blend Distance** extends outside the collider. Zero makes a hard boundary. **Volume Trigger** on the camera can substitute another Transform for distance tests.

- **Weight** from 0 to 1 scales influence. Higher **Priority** applies later to enabled overrides. At full influence it replaces the same field from a lower priority.

- Unchecked fields continue to inherit the earlier result. Duplicate a shared profile before making independent edits to its values.
