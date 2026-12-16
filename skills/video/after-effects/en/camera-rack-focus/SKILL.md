---
name: after-effects-camera-rack-focus
title: "Camera depth of field and focus tracking"
description: "Set the focus plane, animate focus distance and link it to a moving layer in Classic 3D."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: ["Depth of Field", "Focus Distance", "Aperture", "rack focus"]
sources:
  - title: "Cameras, lights, and points of interest in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-layers/camera-layer/cameras-lights-points-interest.html"
  - title: "School of Motion • Working with Cameras in After Effects"
    url: "https://schoolofmotion.com/blog/cameras-after-effects"
---

# Camera depth of field and focus tracking

**Focus Distance** measures distance along the optical axis. For an unrotated camera looking along positive Z, subtract camera Z from the layer’s Z.

1. Open **Composition Settings** with **Cmd+K** (Windows **Ctrl+K**) and choose `3D Renderer > Classic 3D`. Enable 3D on layers at different depths, for example Z **0** and **800**.

2. Choose `Layer > New > Camera`. Set Z to **−1200**, keeping X and Y aligned with the point of interest at Z **0**.

![Focus distance · 1,200 px · 1,600 px · 2,000 px](./assets/diagram.svg)

3. Under **Camera Options** turn **Depth of Field** on. Start with **Aperture 60 px** and **Blur Level 100%**. Preview through **Active Camera** at full resolution.

4. Key **Focus Distance** at **1200** and **2000** twelve frames apart. Select both keys and press **F9**. Increase Aperture if both planes still read sharply.

5. For continuous tracking instead, select the camera and one subject, then `Layer > Camera > Link Focus Distance to Layer`. Disable that expression before returning to hand-keyed focus.

![Near plane sharp  /  Far plane sharp](./assets/preview.png)
