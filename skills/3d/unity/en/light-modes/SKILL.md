---
name: unity-light-modes
title: "Light Explorer and Mixed Lighting modes"
description: "Compare direct light, indirect bounces and static shadows across bake modes."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Light Explorer", "Mixed", "Baked Indirect", "Shadowmask", "Subtractive"]
sources:
  - title: "Unity 6 · Set the Mode of a Light"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/LightModes.html"
  - title: "Unity 6 · Lighting Mode"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/lighting-mode.html"
  - title: "Unity 6 · Light Explorer window"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/LightingExplorer.html"
---

# Light Explorer and Mixed Lighting modes

**Window → Rendering → Light Explorer → Lights**

Compare direct light, indirect bounces and static shadows across bake modes.

- Select several lights and enable **Isolate Selection** to restrict the table. Compare Mode, Intensity and Shadows across rows.

- **Realtime** evaluates direct lighting at runtime. **Baked** stores lighting in lightmaps and probes. Moving a baked light requires another bake.

- For **Mixed** lights open **Window → Rendering → Lighting → Scene → Mixed Lighting**, enable Baked Global Illumination and set **Lighting Mode**.

![Baked Indirect Baked bounce · Shadowmask Static occlusion · Subtractive Baked direct too](./assets/controls.svg)

- **Baked Indirect** bakes bounce light while direct light and shadows remain realtime within shadow distance.

- **Shadowmask** stores static occlusion with up to four overlapping mixed lights per texel. Quality's **Distance Shadowmask** uses realtime shadows nearby and baked static occlusion farther away.

- **Subtractive** bakes direct and indirect lighting for static receivers. Dynamic shadow integration relies on the main directional light. Regenerate lighting after a mode change.
