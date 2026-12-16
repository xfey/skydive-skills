---
name: after-effects-camera-tracked-title
title: "3D Camera Tracker — solving, plane selection and parenting"
description: "Filter tracking points, fit a target plane and align 3D layers to a tracked null."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: [3D Camera Tracker, Track Camera, null object, parenting, match move]
sources:
  - title: "Tracking 3D Camera Movement in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-3d-composition/3d-camera-tracker-effect/tracking-3d-camera-movement.html"
  - title: "Adjust layer properties in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-layers/layer-properties/layer-properties.html"
---

# 3D Camera Tracker — solving, plane selection and parenting

A camera solve estimates the scene from stationary detail. Translation with parallax provides depth cues that a fixed-position pan cannot supply.

1. Select an untransformed footage layer matching the composition size. Choose `Animation > Track Camera` or `Window > Tracker > Track Camera`. Select **3D Camera Tracker** in **Effect Controls** to display solved points.

2. Select points on independently moving objects and press **Delete**. After the solve updates, hover among three well-separated coplanar points. The red target shows plane orientation. Drag its center to set the attachment point.

![Three coplanar points determine the target plane](./assets/plane.svg)

3. **Control-click** the target (Windows **right-click**) and choose **Create Null and Camera**. Choose **Create Null** if this solve already has a camera. The null inherits the target plane’s position and orientation.

4. Enable **3D Layer** on the layer to attach. **Shift-drag** its **Parent & Link** pick whip to the solved null to snap to it. Drag without Shift to retain the existing offset. Keep the solved camera independent.

5. In **Active Camera**, use **P** and **S** to adjust local position and scale. Local **Z = 0** keeps the anchor on the plane. If the layer drifts, check coplanarity and remove moving points before solving again.

![Solved camera and null with a 3D child at local Z = 0](./assets/parent.svg)
