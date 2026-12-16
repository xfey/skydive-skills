---
name: davinci-resolve-tracked-window-relight
title: "Power Window softness and Tracker Clip versus Frame modes"
description: "Set window falloff, constrain tracked motion and keyframe local drift repairs without shifting the whole track."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: [Power Window, Tracker, relighting, keyframes]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Colorist Guide"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Colorist-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 138 · Secondary Windows"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
  - title: "Darren Mostyn · Power Windows"
    url: "https://www.youtube.com/watch?v=GYQXqrYOVl8"
---

# Power Window softness and Tracker Clip versus Frame modes

**Clip** offsets the window across the track. **Frame** lets you animate local offsets relative to the tracked path.

1. On `Color` (**Shift+6**) press **Option+S** (Windows **Alt+S**). Choose `Window > Circle`. Stretch the outline to fit the region and drag the red softness handles to set falloff.
2. In `Tracker > Window`, keep `Pan` and `Tilt` on. Enable `Zoom` for scale changes. Turn off `Rotate` and `3D` for a straight move. Click `Track Forward and Reverse`.

![Window core and feathered outer boundary](./assets/window.svg)

3. For drift during an occlusion, switch `Clip` to `Frame` in the tracker. Add keyframes at the last good and first recovered frames. Between them reposition the ellipse on the worst frame. Refine midway if needed.
4. Use `Primaries > Gamma` to lift midtones by **0.03** as a starting point. Toggle **Cmd+D** (Windows **Ctrl+D**) in motion. If a bright rim follows the contour, widen softness and reduce the lift.

![Two good frames anchor a local position correction](./assets/repair.svg)
