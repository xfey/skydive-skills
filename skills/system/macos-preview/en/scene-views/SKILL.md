---
name: macos-preview-scene-views
title: "3D cameras, renderers and playback"
description: "Frame a USD scene, compare lighting and isolate a frame in macOS 27."
app: macos-preview
app_name: "Apple Preview"
app_version: "macOS 27"
category: system
lang: en
os: [macos]
tags: ["Cameras", "3D Rendering", "Raytracer"]
sources:
  - title: "View 3D files · Apple Support"
    url: "https://support.apple.com/guide/preview/view-3d-files-prvw11474/mac"
  - title: "Keyboard shortcuts · Apple Support"
    url: "https://support.apple.com/guide/preview/keyboard-shortcuts-cpprvw0003/mac"
---

# 3D cameras, renderers and playback

Frame a USD scene, compare lighting and isolate a frame in macOS 27.

1. `View > Cameras` shows live thumbnails. Select a camera to look through it or choose **Perspective** for free navigation. Locking the camera prevents orbiting, panning and zooming.

2. Drag to orbit, drag with two fingers to pan and pinch to zoom. `View > Zoom to Selection` (`⇧⌘8`) fits the selected object or the entire scene if nothing is selected.

3. Choose `View > 3D Rendering`. RealityKit previews Apple platform appearance, OpenUSD Storm supports a wide range of USD content and **Raytracer** uses physically based rendering.

![Orbit · Drag  /  Frame · ⇧⌘8  /  Play once · ⌥ + click](./assets/diagram.svg)

4. Choose an **Environment** to compare lighting. **Photoreal Rendering** disables environment and renderer controls and relies on scene lights.

5. Press Space to play or pause. `⌥`-click Play for one pass. Click the time display to switch between frame count and elapsed time, then scrub to a frame.

6. Pause before selecting or moving objects and editing annotations. For permanent changes to model size or orientation use `Tools > Adjust Size`.
