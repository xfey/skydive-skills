---
name: final-cut-pro-stabilization
title: "Stabilization methods and rolling shutter"
description: "Separate unwanted camera motion from intentional movement and sensor skew."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["InertiaCam", "SmoothCam", "Rolling Shutter"]
sources:
  - title: "Apple · Correct shaky video"
    url: "https://support.apple.com/guide/final-cut-pro/correct-shaky-video-verbacf92b/mac"
  - title: "Apple · Manage render files"
    url: "https://support.apple.com/guide/final-cut-pro/manage-render-files-ver68a8c250/mac"
---

# Stabilization methods and rolling shutter

Stabilization shifts and scales frames. More compensation usually consumes more of the image border.

1. Isolate a continuous shot with **⌘B**. In the Video inspector (**⌘4**) enable `Stabilization`. Automatic chooses a method after analysis.

2. Use InertiaCam for pans and zooms. Raise Smoothing gradually. If analysis offers Tripod Mode, enable it for an intended locked view.

![Motion correction and crop · Camera path / Smoothed path / Usable frame](./assets/diagram.svg)

3. Use SmoothCam for separate translation, rotation and scale smoothing. Reduce scale smoothing if deliberate zooms start pulsing.

4. Enable `Rolling Shutter` for leaning verticals or wobble during movement. Compare edges with each correction toggled separately and render with **⌃R**.
