---
name: after-effects-warp-stabilizer-framing
title: "Warp Stabilizer VFX methods and framing"
description: "Compare Smooth Motion with No Motion and balance local warping, crop and automatic scaling."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Warp Stabilizer VFX", "Smooth Motion", "framing", "Auto-scale"]
sources:
  - title: "Tracking and stabilization motion workflows in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/animate-in-after-effects/track-motion/tracking-stabilizing-motion-cs5.html"
  - title: "School of Motion • How to Stabilize Footage in After Effects"
    url: "https://schoolofmotion.com/blog/stabilize-footage-in-after-effects"
---

# Warp Stabilizer VFX methods and framing

Separate cuts before analyzing. One stabilization pass should follow one continuous camera move.

1. Use **Shift+Cmd+D** (Windows **Shift+Ctrl+D**) at a cut. Select the shot and apply `Effect > Distort > Warp Stabilizer VFX`. Wait for analysis and stabilization.

2. Set **Result > Smooth Motion** and try **Smoothness 5–10%** for a pan. Use **No Motion** for a static framing with persistent background detail.

![Framing · Camera path · Stabilize only · Auto-scale](./assets/diagram.svg)

3. Set **Borders > Framing > Stabilize Only** to see the full moving boundary. Identify the frame that would force the largest zoom.

4. If straight lines ripple under **Subspace Warp**, switch **Method** to **Position, Scale, Rotation**. Try **Position** when a passing foreground object drives unwanted rotation.

5. Return to **Stabilize, Crop, Auto-scale**. Read **Auto-scale** and lower Smoothness if framing is too tight. For a speed change, precompose the stabilized result and remap the outer layer.
