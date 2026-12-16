---
name: unity-camera-stacking
title: "Base and Overlay camera stacks and depth"
description: "Order camera output, partition visible layers and decide whether overlays inherit depth."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["URP", "Camera Stack", "Culling Mask", "Clear Depth"]
sources:
  - title: "Unity 6 · Add and remove cameras in a camera stack in URP"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/urp/cameras/add-and-remove-cameras-in-a-stack.html"
  - title: "Unity 6 · Camera Inspector window reference for URP"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/urp/camera-component-reference.html"
---

# Base and Overlay camera stacks and depth

**Camera Inspector → Render Type → Base**

Order camera output, partition visible layers and decide whether overlays inherit depth.

- Choose a Universal Renderer supporting stacking. The Base camera owns the output target and exposes **Stack**.

- On a second Camera select **Overlay** with a compatible renderer. An Overlay needs a Base stack to contribute.

- Return to **Base → Stack → +**, add the Overlay and drag entries to reorder. Later entries render over earlier color.

![Base Initial color · Overlay Depth test · Stack Final output](./assets/controls.svg)

- On each camera use **Rendering → Culling Mask** to partition GameObject layers. Including the same layer twice can redraw its geometry.

- Leave **Clear Depth** off to test against earlier depth. Match projection and view for consistent occlusion between cameras.

- Enable **Clear Depth** to retain prior color but reset occlusion. For one final post-processing pass enable it only on the last active camera.
