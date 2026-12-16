---
name: premiere-pro-speed-ramp-curves
title: "Time Remapping: Split Speed Keyframes and Bézier Ramps"
description: "Set segment speeds, spread transitions and shape acceleration with Bézier handles."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["time remapping", "speed ramp", "Bézier", "keyframes"]
sources:
  - title: "Change clip speed with Time Remapping in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/change-clip-speed/change-clip-speed-and-duration-using-time-remapping.html"
  - title: "Apply time interpolation methods in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/change-clip-speed/apply-time-interpolation-methods-to-adjust-clip-speed.html"
  - title: "Render sequence sections in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/render-and-export/render-sequences-for-playback/render-a-section-of-a-sequence.html"
  - title: "Slow Motion, Speed Ramps and Freeze Frames | Premiere Pro Tutorial — Premiere Gal"
    url: "https://premieregal.com/blog/2018/3/28/slow-motion-speed-ramps-and-freeze-frames-premiere-pro-tutorial"
  - title: "PR2022创意进阶案例教程-我要自学网"
    url: "https://www.51zxw.net/List.aspx?cid=1285"
---

# Time Remapping: Split Speed Keyframes and Bézier Ramps

Height on the speed graph sets playback rate. Horizontal distance between keyframe halves sets transition duration.

1. Leave space after the shot and expand its video track. Right-click the clip and choose **Show Clip Keyframes > Time Remapping > Speed**.

2. **Cmd-click** (Windows **Ctrl-click**) the speed line at each rate change. Drag a segment up for faster playback or down for slower playback. **100%** is normal speed.

![Open the speed keyframe into a ramp](./assets/speed-transition.svg)

3. Drag half a speed keyframe sideways to open a ramp. Coincident halves give an abrupt switch. A flat line between ramps holds a constant speed.

4. Select a transition and bend its blue Bézier handles toward horizontal at both ends. Widen the transition for a gentler rate change. Moving the entire keyframe shifts the timing.

5. Set **I / O** around the ramp and choose **Sequence > Render In to Out**. A rate change shifts downstream source frames within the clip. Linked audio keeps its own speed.

![Deceleration, constant speed and acceleration](./assets/ramp.svg)
