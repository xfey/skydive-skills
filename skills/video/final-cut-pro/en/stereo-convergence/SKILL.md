---
name: final-cut-pro-stereo-convergence
title: "Spatial video and stereoscopic convergence"
description: "Place picture detail or titles at a chosen depth in a stereoscopic project."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["spatial video", "Convergence", "Anaglyph Monochrome"]
sources:
  - title: "Apple · Create a stereo video project"
    url: "https://support.apple.com/guide/final-cut-pro/create-a-stereo-video-project-ver970fa1ccc/mac"
  - title: "Apple · Adjust stereo video properties"
    url: "https://support.apple.com/guide/final-cut-pro/adjust-stereo-video-properties-ver11c2f8496/mac"
  - title: "Apple · Edit stereo and spatial video"
    url: "https://support.apple.com/guide/final-cut-pro/edit-stereo-and-spatial-video-vera1a97efe0/mac"
  - title: "Apple · Export or share stereo and spatial video"
    url: "https://support.apple.com/guide/final-cut-pro/export-or-share-stereo-and-spatial-video-ver99fb54a8e/mac"
---

# Spatial video and stereoscopic convergence

Zero parallax puts a feature at the screen plane. Negative parallax brings it forward and positive parallax moves it behind.

1. Use **⌘N** and custom settings for a spatial or stereoscopic project. Set per-eye resolution and frame rate to match the source.

2. Select a clip and choose `View > Show Stereoscopic As > Anaglyph Monochrome` in the viewer. Red and cyan edges reveal horizontal displacement.

![Parallax and the screen plane · Negative / Zero / Positive](./assets/diagram.svg)

3. In the Video inspector adjust Convergence until the desired reference edges coincide. Inspect frame borders because compensating offsets can require scaling.

4. Select a title and adjust its own Convergence for a separate depth plane. Restore Both Eyes and use a spatial or stereoscopic destination for paired output.
