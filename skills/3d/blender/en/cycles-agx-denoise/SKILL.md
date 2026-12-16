---
name: blender-cycles-agx-denoise
title: "Balance Cycles sampling, OpenImageDenoise and AgX"
description: "Compare a fixed render region at two noise thresholds, preserve fine detail and deliver a display-ready image or linear EXR."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Cycles", "AgX", "OpenImageDenoise", "sampling", "EXR"]
sources:
  - title: "Blender 4.5 · Sampling"
    url: "https://docs.blender.org/manual/en/4.5/render/cycles/render_settings/sampling.html"
  - title: "Blender 4.5 · Color Management"
    url: "https://docs.blender.org/manual/en/4.5/render/color_management.html"
  - title: "Blender 5.0 · Sampling"
    url: "https://docs.blender.org/manual/en/5.0/render/cycles/render_settings/sampling.html"
  - title: "Blender Guru · 10 Easy Ways to Render Faster in Blender"
    url: "https://www.blenderguru.com/posts/10-easy-ways-to-render-faster-in-blender"
---

# Balance Cycles sampling, OpenImageDenoise and AgX

Include a shadow, a glossy edge and fine lettering in one test region. They reveal different sampling failures.

1. Choose `Render Properties → Render Engine → Cycles`. In camera view press **Ctrl+B** and drag a region. Keep resolution and lighting fixed.
2. In **Sampling → Render** enable **Noise Threshold 0.03**, set **Max Samples 256** and **Min Samples 0** for automatic minimums. Disable render denoising for the first **F12**.
3. Compare at **0.01**. Adaptive sampling stops clean pixels early. Raise the cap to **512** if the noisy areas already exhaust 256 samples.

![Adaptive sampling · Clean pixels stop early · Shadow reaches cap](./assets/setup-sample.svg)

4. Enable **Render → Denoise** under Sampling, choose **OpenImageDenoise**, **Albedo + Normal**, **Prefilter → Accurate**. Compare lettering at 100%. Increase source samples if thin strokes smear.
5. Set `Color Management → View Transform` to **AgX**. Start at **Exposure 0**. A change of **+1** doubles the scene-linear values before display mapping. Choose Look after exposure.
6. Clear the region with **Ctrl+Option+B** (Windows **Ctrl+Alt+B**) in camera view. Render again. Save PNG with **Save As Render** for the AgX appearance or OpenEXR for scene-linear compositing.

![Output paths · Linear image · PNG · OpenEXR](./assets/result-net.svg)
