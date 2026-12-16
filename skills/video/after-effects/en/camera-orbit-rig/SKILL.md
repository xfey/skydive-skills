---
name: after-effects-camera-orbit-rig
title: "Two-node cameras — orbit pivot and dolly distance"
description: "Align a 3D null with the point of interest to separate orbit angle from camera distance."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Two-Node Camera", "orbit", "null object", "parallax"]
sources:
  - title: "Cameras, lights, and points of interest in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-layers/camera-layer/cameras-lights-points-interest.html"
  - title: "Use 3D layers in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-layers/3d-layers/3d-layers.html"
  - title: "School of Motion • Working with Cameras in After Effects"
    url: "https://schoolofmotion.com/blog/cameras-after-effects"
---

# Two-node cameras — orbit pivot and dolly distance

A two-node camera aims at its **Point of Interest**. Parenting it to a 3D null at that point isolates orbit rotation from radial movement.

1. Enable **3D Layer** on the layers that should respond to the camera. Choose the orbit center in composition coordinates. The center of a 1920 × 1080 frame at Z = 0 is **960, 540, 0**.

2. Choose `Layer > New > Camera` and set **Type > Two-Node Camera**. Set **Point of Interest** to the orbit center. Start **Position** at the same X and Y with Z offset by the desired radius, for example **−1800 px**.

![Top view • constant radius · −30° · 0° · +30°](./assets/diagram.svg)

3. Create `Layer > New > Null Object` with **Shift+Option+Cmd+Y** (Windows **Shift+Alt+Ctrl+Y**). Enable 3D, retain a zero anchor and set **Position** to the same orbit center.

4. Drag the camera’s **Parent & Link** pick whip to the null without Shift. Press **R** on the null. Animate **Y Rotation** for horizontal orbits, **X Rotation** for vertical orbits. A range of **−30° to +30°** covers a 60° arc.

5. Use **2 Views** with **Top** and **Active Camera**. Adjust local Z on the camera for a dolly. For a fixed pivot, check that local **Point of Interest** remains at **0, 0, 0**.
