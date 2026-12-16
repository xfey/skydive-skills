---
name: blender-cycles-agx-denoise
title: "Cycles adaptive sampling, OpenImageDenoise and AgX output"
description: "Set the adaptive noise target and sample cap, then choose denoising inputs and a display or scene-linear output."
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

# Cycles adaptive sampling, OpenImageDenoise and AgX output

Sampling controls source noise. Denoising filters the result before the display transform.

- Choose `Render Properties → Render Engine → Cycles`. In camera view press **Ctrl+B** and drag a region. Keep resolution and lighting fixed.

- In **Sampling → Render** enable **Noise Threshold 0.03**, set **Max Samples 256** and **Min Samples 0** for automatic minimums. Disable render denoising for the first **F12**.

- Adaptive sampling stops clean pixels early. Reducing the threshold to **0.01** requests less residual noise. Raise the cap to **512** if the noisy areas already exhaust 256 samples.

![Adaptive sampling · Clean pixels stop early · Shadow reaches cap](./assets/setup-sample.svg)

- Enable **Render → Denoise** under Sampling, choose **OpenImageDenoise**, **Albedo + Normal**, **Prefilter → Accurate**. Compare lettering at 100%. Increase source samples if thin strokes smear.

- Set `Color Management → View Transform` to **AgX**. Start at **Exposure 0**. A change of **+1** doubles the scene-linear values before display mapping. Choose Look after exposure.

- Clear the region with **Ctrl+Option+B** (Windows **Ctrl+Alt+B**) in camera view. Render again. Save PNG with **Save As Render** for the AgX appearance or OpenEXR for scene-linear compositing.

![Output paths · Linear image · PNG · OpenEXR](./assets/result-net.svg)
