---
name: after-effects-photo-depth-parallax
title: "Layered PSD import and 2.5D parallax compensation"
description: "Calculate scale and position from layer depth and camera zoom to preserve the projected framing."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["parallax", "layered PSD", "2.5D", "camera"]
sources:
  - title: "Preparing and importing still images in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/import-files/import-still-images/preparing-importing-still-images.html"
  - title: "Cameras, lights, and points of interest in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-layers/camera-layer/cameras-lights-points-interest.html"
  - title: "School of Motion • Tutorial: Create a 3D Scene from a Photo in After Effects"
    url: "https://schoolofmotion.com/blog/3d-photo-after-effects"
---

# Layered PSD import and 2.5D parallax compensation

Prepare separate foreground, middle and painted-through background layers. Fill areas that the foreground will uncover.

1. Import the PSD with **Cmd+I** (Windows **Ctrl+I**) as **Composition** at document size. In the resulting comp keep the layers’ anchors centered in the full canvas. Enable 3D for all three.

2. Create a **One-Node Camera** with zero rotation at the comp center, Z **−1500**. In **Camera Options** set **Zoom 1500 px**. Keep the middle layer at Z **0**, Scale **100%**.

![Camera truck · Near • −300 · Mid • 0 · Far • +600](./assets/diagram.svg)

3. Send the background to Z **600** and scale it to **140%**. Bring the foreground to Z **−300** and set **80%**. The scale factor is distance to camera divided by Zoom.

4. For cropped layers, multiply each anchor’s X and Y displacement from the frame center by that same factor before adding it back to the center. Compare with the original at frame 0.

5. Animate camera **Position (P)** sideways by **80 px** over three seconds. The foreground travels farther on screen. Extend the background or shorten travel if edges appear.
