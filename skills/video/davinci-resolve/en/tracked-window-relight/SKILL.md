---
name: davinci-resolve-tracked-window-relight
title: "Relight a moving face with a tracked Power Window"
description: "Follow a face with a feathered ellipse and repair drift through a brief occlusion in Frame mode."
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

# Relight a moving face with a tracked Power Window

For a backlit portrait, keep the bright sky steady as the subject moves. Start on a clear frame near the middle of the move.

1. On `Color`, press **Option+S** (Windows **Alt+S**). Choose `Window > Circle` and stretch it into an ellipse over the cheeks. Drag the red softness handles until the falloff spans the jaw.
2. In `Tracker > Window`, keep `Pan` and `Tilt` on. Enable `Zoom` for a walk toward camera. Turn off `Rotate` and `3D` for a straight move. Click `Track Forward and Reverse`.

![Softness spans the jaw while the center follows the cheeks](./assets/window.svg)

3. For drift behind a hand, switch `Clip` to `Frame` in the tracker. Add keyframes at the last good and first recovered frames. Between them reposition the ellipse on the worst frame. Refine midway if needed.
4. Use `Primaries > Gamma` to lift midtones by **0.03** as a starting point. Toggle **Cmd+D** (Windows **Ctrl+D**) in motion. If a bright rim follows the jaw, widen softness and reduce the lift.

![Two good frames anchor a local position correction](./assets/repair.svg)
