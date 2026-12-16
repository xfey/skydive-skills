---
name: premiere-pro-anchored-effect-presets
title: "Save a fixed-length push-in as an anchored preset"
description: "Save a ten-frame move, anchor it to either edge or scale it proportionally across new shots."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["effect preset", "keyframes", "anchor to in point", "scale"]
sources:
  - title: "Create effect presets in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/apply-video-effects/create-effect-presets.html"
  - title: "Apply effect presets in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/apply-video-effects/apply-effect-presets.html"
  - title: "Animate layers using Effect Controls in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-text-images/insert-images-and-graphics/animate-layers-using-the-effect-controls-panel.html"
---

# Save a fixed-length push-in as an anchored preset

An opening push should last ten frames on both a 50-frame and a 100-frame shot. The preset type determines the timing.

1. Apply **Transform** from **Effects** (**Shift+7**) to a 50-frame shot. In **Effect Controls** (**Shift+5**) enable the **Scale** stopwatch at the first frame and set 100%.
2. Advance ten frames and enter **108%**. Right-click the last keyframe and choose **Temporal Interpolation > Ease In** for a soft landing.

![Ten frames to ease into the landing](./assets/push.svg)

3. Select the **Transform** effect heading and choose **Save Preset** from the panel menu. Name it Push 10f and choose **Anchor To In Point**.
4. Drag **Effects > Presets > Push 10f** onto the 100-frame clip. The second key stays ten frames after the start. **Scale** would stretch the move to roughly 20 frames.
5. For an exit variant, build the move at the source clip’s tail and save with **Anchor To Out Point**. A last key four frames before the end retains that offset.

![Anchor or stretch a ten-frame move](./assets/anchor.svg)
