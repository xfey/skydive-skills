---
name: unity-shader-surface
title: "Shader Graph transparency, clipping and depth writes"
description: "Separate fragment rejection from blending and control how surviving pixels affect later draws."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["URP", "Alpha Clipping", "Transparent", "Depth Write"]
sources:
  - title: "Shader Graph 17 · Graph Settings Tab"
    url: "https://docs.unity3d.com/Packages/com.unity.shadergraph@17.0/manual/Graph-Settings-Tab.html"
  - title: "Shader Graph 17 · Surface options"
    url: "https://docs.unity3d.com/Packages/com.unity.shadergraph@17.0/manual/surface-options.html"
---

# Shader Graph transparency, clipping and depth writes

**Shader Graph → Graph Inspector → Graph Settings → Universal**

Separate fragment rejection from blending and control how surviving pixels affect later draws.

- In a URP Lit graph inspect **Surface Type**. **Opaque** normally writes depth and replaces covered color.

- Enable **Alpha Clipping**. Connect a mask to Fragment **Alpha** and a Float to **Alpha Clip Threshold**. Values below threshold are discarded.

- With threshold 0.5, alpha 0.3 disappears and 0.7 survives. On an opaque surface the surviving pixel remains opaque.

![Alpha Continuous mask · Clip ≥ 0.5 Binary coverage · Z Write Depth stored](./assets/controls.svg)

- For partial coverage choose **Transparent → Alpha** blending. **Additive** accumulates light and **Premultiply** changes how source alpha participates.

- **Depth Write → Auto** normally disables writes for transparent surfaces. **Force Enabled** can occlude later transparent layers. **Depth Test** separately decides visibility.

- Save the graph. With **Allow Material Override** enabled, inspect the material's Surface Options too. Compare intersecting surfaces from both directions.
