---
name: unity-occlusion-bake
title: "Occlusion Culling bake cells and visualization"
description: "Classify blockers and hidden renderers, preserve small openings and test visibility from a camera cell."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Occlusion Culling", "Occluder Static", "Occludee Static", "Visualization"]
sources:
  - title: "Unity 6 · Set up a scene for occlusion culling"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/occlusion-culling-getting-started.html"
  - title: "Unity 6 · Occlusion Culling window reference"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/occlusion-culling-window.html"
---

# Occlusion Culling bake cells and visualization

**Window → Rendering → Occlusion Culling → Object**

Classify blockers and hidden renderers, preserve small openings and test visibility from a camera cell.

- Set large fixed opaque surfaces to **Occluder Static**. Set stationary renderers that can disappear behind them to **Occludee Static**.

- An object can have both flags. Dynamic renderers with **Dynamic Occlusion** can be hidden but do not become baked blockers.

- In **Bake**, lower **Smallest Occluder** to account for smaller blockers at the cost of finer cells, longer bakes and more data.

![Occluder Static barrier · Bake Visibility cells · Camera Visible subset](./assets/controls.svg)

- **Smallest Hole** is the smallest gap worth seeing through. Set it below relevant openings to prevent objects disappearing through them.

- Click **Bake** and enable **Occlusion Culling** on the Camera. Select it and open **Visualization** to inspect cells and visible renderers.

- Move the camera across openings. Rebuild after static geometry changes and compare CPU culling cost with saved rendering work.
