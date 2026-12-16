---
name: premiere-pro-warp-stabilizer-tuning
title: "Stabilize a walking shot without bending architecture"
description: "Choose a motion model, reveal the moving borders and trade smoothing against crop and perspective distortion."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["Warp Stabilizer", "handheld", "subspace warp", "auto-scale"]
sources:
  - title: "Stabilize shaky footage with Warp Stabilizer in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/commonly-used-effects/stabilize-shaky-footage-using-warp-stabilizer.html"
  - title: "Adjust Warp Stabilizer settings in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/commonly-used-effects/warp-stabilizer-settings.html"
  - title: "Manage nested sequences in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/edit-nested-sequences/about-nested-sequences.html"
---

# Stabilize a walking shot without bending architecture

A walking shot should keep its forward travel. Use door frames to judge wobble and the crop readout to judge lost framing.

1. Trim to one continuous move. If clip and sequence dimensions differ, right-click **Nest** and apply stabilization to the nest. Press **Shift+7** and drag **Video Effects > Distort > Warp Stabilizer** onto the shot.
2. After analysis, open **Effect Controls** with **Shift+5**. Set **Result > Smooth Motion** and start **Smoothness** at **5–10%**. Reserve **No Motion** for a nearly static viewpoint.

![Choose the motion model](./assets/methods.svg)

3. If verticals ripple under **Subspace Warp**, switch **Method** to **Position, Scale, Rotation**, then **Position** for a pure translation. Compare the door frames mid-stride.
4. Choose **Framing > Stabilize Only** to see moving black borders. Restore **Stabilize, Crop, Auto-scale** and read the scale. A jump to 120% means substantial lost field of view.
5. Lower smoothness or move **Advanced > Crop Less ↔ Smooth More** toward less crop. If you extend the source range, click **Analyze** again so new frames are included.

![More scale leaves less of the shot](./assets/crop.svg)
