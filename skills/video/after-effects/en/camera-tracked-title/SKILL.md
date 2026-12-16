---
name: after-effects-camera-tracked-title
title: "Anchor a 3D title to a tracked wall"
description: "Solve a moving camera, fit a plane to stationary detail, and snap 3D text to a tracking null."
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

# Anchor a 3D title to a tracked wall

Use a continuous shot with visible parallax. A sideways camera move gives the solver more depth information than a pan from a tripod.

1. Select an untransformed shot matching the composition size. Choose `Animation > Track Camera`. After analysis and solving, select **3D Camera Tracker** in **Effect Controls** to show the points.
2. Delete points that ride on people or cars. After the solve updates, hover between three widely spaced points on the same wall. Check the red target’s tilt and drag its center to the desired anchor.

![Three coplanar points define a target while a moving detail is excluded](./assets/plane.svg)

3. **Control-click** the target (Windows **right-click**) and choose **Create Null and Camera**. If this solve already has a camera, choose **Create Null**. Rename the null **Wall**.
4. Turn on the text layer’s **3D Layer** cube. Hold **Shift** while dragging its **Parent & Link** pick whip to Wall to snap the child to the parent. Keep the camera independent.
5. In **Active Camera**, adjust the text’s **Scale (S)** and local **Position (P)**. Keep local Z at **0** for a flush sign. If the title slides at the end of the move, check that all three points lie on the wall, clear of foreground trim.

![The solved camera views a null with a 3D text child](./assets/parent.svg)
