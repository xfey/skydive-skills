---
name: obs-studio-canvas-output-scaling
title: "Canvas resolution, downscaling and frame rate"
description: "Keep layout coordinates stable while changing output size, sampling and frame cadence."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Base (Canvas) Resolution", "Output (Scaled) Resolution", "Downscale Filter", "Fractional FPS Value"]
sources:
  - title: "Aspect Ratio Guide"
    url: "https://obsproject.com/kb/aspect-ratio-guide"
  - title: "Encoding Performance Troubleshooting"
    url: "https://obsproject.com/kb/encoding-performance-troubleshooting"
  - title: "OBS Studio · frontend · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/en-US.ini"
---

# Canvas resolution, downscaling and frame rate

`Settings > Video` separates the coordinate system used to place sources from the resolution delivered to the output pipeline.

1. Set `Base (Canvas) Resolution` to the working size. Changing it can alter framing across scenes. Keep it at 1920x1080 when only the delivered frame needs to shrink.

2. Set `Output (Scaled) Resolution` to 1280x720 for a 2/3 linear scale and 4/9 as many pixels. Keep the aspect ratios equal to preserve shapes.

3. Under `Downscale Filter` choose `Bicubic (Sharpened scaling, 16 samples)` for a balanced resize, `Lanczos (Sharpened scaling, 36 samples)` for fine detail with possible edge ringing, or `Area (Weighted sum, 4/6/9 samples)` for area averaging. Matching resolutions bypass downscaling.

![A 1920 × 1080 canvas reduced to a 1280 × 720 output frame](./assets/diagram.svg)

4. Use `Common FPS Values` for preset rates. For 59.94 fps use `Fractional FPS Value` with **60000 / 1001**. Halving 60 fps to 30 doubles the frame budget from 16.7 to 33.3 ms.

5. Use `Rescale Output` in the relevant advanced output only when it needs a different size. A second resize costs work and can soften fine edges.
