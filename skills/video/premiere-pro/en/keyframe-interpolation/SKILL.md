---
name: premiere-pro-keyframe-interpolation
title: "Keyframe Interpolation: Temporal Easing and Spatial Paths"
description: "Separate the speed of a property change from the shape of a motion path."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["keyframes", "temporal interpolation", "spatial interpolation", "Bézier"]
sources:
  - title: "Change keyframe interpolation in After Effects"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/control-effects-and-transitions-using-keyframes/change-keyframe-interpolation-method.html"
  - title: "Create and adjust Bezier keyframes in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/control-effects-and-transitions-using-keyframes/control-effect-changes-using-bezier-keyframe-interpolation.html"
  - title: "Edit keyframe graphs in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/control-effects-and-transitions-using-keyframes/edit-keyframes-graphs.html"
---

# Keyframe Interpolation: Temporal Easing and Spatial Paths

Temporal interpolation controls values over time. Spatial interpolation controls the route between positions.

1. Press **Shift+5** for **Effect Controls**. Expand **Motion**, enable the **Position** stopwatch and change position at a later frame. Drag keys horizontally to change elapsed time.

2. Right-click a key > **Temporal Interpolation**. **Linear** gives a constant rate between values. **Hold** maintains the current value until the next key.

3. Use **Ease Out** on the departure key and **Ease In** on the arrival key. Expand the property graph and drag handles to reshape acceleration without moving the endpoints.

![Value against time with fixed endpoints](./assets/controls.svg)

4. For **Position** choose **Spatial Interpolation > Linear** for straight segments. Choose **Bézier** and select **Motion** to edit the path handles in **Program Monitor**.

5. **Auto Bézier** recalculates tangents when neighboring keys move. **Continuous Bézier** links handle directions for manual smoothing. Plain **Bézier** allows independent tangents.
