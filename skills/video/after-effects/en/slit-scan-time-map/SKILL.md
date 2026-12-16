---
name: after-effects-slit-scan-time-map
title: "Time Displacement with luminance maps"
description: "Map grayscale values to past and future frames and control temporal sampling resolution."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Time Displacement", "slit scan", "gradient", "time map"]
sources:
  - title: "Using time effects in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/time-effects.html"
  - title: "Generate effects in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/generate-effects.html"
---

# Time Displacement with luminance maps

Time Displacement replaces each pixel with the same location from another frame. Gradient direction controls how the sampling time changes across the image.

1. Leave source handles at both ends at least as long as the maximum time shift. If motion comes from layer transforms, precompose with all attributes moved inside.

2. On a full-frame solid use `Effect > Generate > Gradient Ramp`. Draw a linear ramp from black at the top to white at the bottom. Precompose it with **Shift+Cmd+C** (Windows **Shift+Ctrl+C**) and move all attributes inside.

![Vertical time map · Black • −6f · Gray • 0 · White • +6f](./assets/diagram.svg)

3. Hide the ramp. On the moving shot choose `Effect > Time > Time Displacement` and choose the ramp precomp under **Time Displacement Layer**.

4. **Max Displacement Time (sec)** sets the shift in either direction. At **24 fps**, **0.25 s** reads six frames back at black and six ahead at white. Midgray holds the current frame. Keep **Time Resolution (fps)** at or below the source frame rate.

5. Swap ramp colors to reverse the time gradient. Adjust **Curves** inside the map precomp for nonlinear sampling. Trim the end handles after applying the effect.

![Same instant  /  Time varies by row](./assets/preview.png)
