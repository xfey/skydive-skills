---
name: unity-canvas-scaling
title: "Canvas render modes and screen-size matching"
description: "Choose screen or world rendering and predict how reference pixels scale on another aspect ratio."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["uGUI", "Canvas", "Canvas Scaler", "Match Width Or Height"]
sources:
  - title: "uGUI 2.0 · Canvas"
    url: "https://docs.unity3d.com/Packages/com.unity.ugui@2.0/manual/class-Canvas.html"
  - title: "uGUI 2.0 · Canvas Scaler"
    url: "https://docs.unity3d.com/Packages/com.unity.ugui@2.0/manual/script-CanvasScaler.html"
---

# Canvas render modes and screen-size matching

**GameObject → UI → Canvas → Inspector → Render Mode**

Choose screen or world rendering and predict how reference pixels scale on another aspect ratio.

- **Screen Space – Overlay** draws above the scene without a camera. Keep the root Overlay Canvas at hierarchy root.

- **Screen Space – Camera** requires a Render Camera. **Plane Distance** locates the UI plane relative to clipping planes and nearby geometry.

- **World Space** uses the Rect Transform as a scene surface. Scale it to world dimensions and assign the Event Camera for pointer events.

![Match 0 Width ×1.5 · Match 0.5 Mean ×1.225 · Match 1 Height ×1](./assets/controls.svg)

- For screen modes select **Canvas Scaler → UI Scale Mode → Scale With Screen Size**. Enter design dimensions under **Reference Resolution**.

- Choose **Match Width Or Height**. At Match 0 the factor is screen width ÷ reference width. At 1 use the height ratio. At 0.5 use their geometric mean.

- From 1600×900 to 2400×900 the three factors are 1.5, about 1.225 and 1. Test these in the Game view resolution list.
