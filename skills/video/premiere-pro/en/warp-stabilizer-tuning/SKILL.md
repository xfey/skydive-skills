---
name: premiere-pro-warp-stabilizer-tuning
title: "Warp Stabilizer: Motion Models, Smoothness and Auto-scale"
description: "Choose a stabilization model and trade residual motion against crop and geometric distortion."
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

# Warp Stabilizer: Motion Models, Smoothness and Auto-scale

The motion model controls how frames can deform. Framing determines how Premiere hides or exposes moving edges.

1. Trim to one continuous move. If clip and sequence dimensions differ, right-click **Nest** and apply stabilization to the nest. Press **Shift+7** and drag **Video Effects > Distort > Warp Stabilizer** onto the shot.

2. After analysis, open **Effect Controls** with **Shift+5**. Set **Result > Smooth Motion** and start **Smoothness** at **5–10%**. Reserve **No Motion** for a nearly static viewpoint.

![Choose the motion model](./assets/methods.svg)

3. **Method > Position** translates the frame. **Position, Scale, Rotation** adds uniform transforms. **Perspective** adjusts the whole plane. **Subspace Warp** deforms local regions and can bend straight lines.

4. Choose **Framing > Stabilize Only** to reveal moving borders. **Stabilize, Crop, Auto-scale** fills the frame. At 120% scale, about 83% of each original dimension fits.

5. Lower smoothness or move **Advanced > Crop Less ↔ Smooth More** toward less crop. If you extend the source range, click **Analyze** again so new frames are included.

![More scale leaves less of the shot](./assets/crop.svg)
