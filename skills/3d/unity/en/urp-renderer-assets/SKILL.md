---
name: unity-urp-renderer-assets
title: "URP Asset, Renderer List and camera overrides"
description: "Trace the active pipeline from project defaults to the renderer used by one camera."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["URP Asset", "Universal Renderer", "Graphics", "Quality"]
sources:
  - title: "Unity 6 · Create a Universal Render Pipeline asset"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/urp/urp-asset-create.html"
  - title: "Unity 6 · Universal Render Pipeline asset reference for URP"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/urp/universalrp-asset.html"
---

# URP Asset, Renderer List and camera overrides

**Assets → Create → Rendering → URP Asset (with Universal Renderer)**

Trace the active pipeline from project defaults to the renderer used by one camera.

- This creates a pipeline asset and a separate Universal Renderer Data asset in Project.

- Assign the pipeline asset in **Edit → Project Settings → Graphics → Default Render Pipeline**. An empty default with no quality override uses Built-in.

- Inspect **Quality → Render Pipeline Asset** for the active level. A populated slot takes precedence over Graphics.

![Graphics Project default · Quality Level override · Camera Renderer entry](./assets/controls.svg)

- In that URP Asset adjust **Render Scale** for internal color resolution. At 0.8 each dimension is 80%, about 64% of the pixels.

- Expand **Renderer List**, add compatible renderer data and mark a default. Select the renderer data itself for **Rendering Path** and features.

- On **Camera → Rendering → Renderer** choose the default or a list entry. A feature on another renderer cannot affect this camera.
