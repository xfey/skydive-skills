---
name: unity-render-objects
title: "Render Objects pass filters and depth overrides"
description: "Schedule a filtered draw, retain source properties selectively and test pixels against existing depth."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["URP", "Render Objects", "Renderer Feature", "Depth Test"]
sources:
  - title: "Unity 6 · Render Objects Renderer Feature reference for URP"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/urp/renderer-features/renderer-feature-render-objects.html"
  - title: "Unity 6 · Example of creating a custom rendering effect using a Render Objects Renderer Feature in URP"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/urp/renderer-features/how-to-custom-effect-render-objects.html"
---

# Render Objects pass filters and depth overrides

**Universal Renderer Data → Add Renderer Feature → Render Objects**

Schedule a filtered draw, retain source properties selectively and test pixels against existing depth.

- Select the renderer used by the camera. Give the pass a recognizable name for Frame Debugger.

- **Event** sets the injection point. Choose **AfterRenderingOpaques** when the pass needs opaque depth already written.

- **Filters → Queue** selects opaque or transparent materials. **Layer Mask** narrows camera-visible objects by GameObject layer.

![Queue + Layer Visible subset · Event After opaques · Greater Hidden fragments](./assets/controls.svg)

- **Pass Names** matches shader LightMode tags. A mismatched tag can leave the pass empty even when the layer matches.

- **Override Mode → Material** replaces all material values. **Shader** retains compatible properties but loses SRP Batcher compatibility for this draw.

- Enable **Depth**, set **Depth Test → Greater** for fragments behind existing depth and disable **Write Depth** to preserve it. Normal draws still run unless filtered separately.
