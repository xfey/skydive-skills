---
name: premiere-pro-speed-ramp-curves
title: "Ease a speed ramp around the peak of an action"
description: "Split speed keyframes and shape Bézier handles so a fast move settles into slow motion and accelerates out."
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

# Ease a speed ramp around the peak of an action

Use a silent 50 fps shot in a 25 fps sequence. Keep the jump at half speed and compress the run-up and landing.

1. Leave space after the shot and expand its video track. Right-click the clip and choose **Show Clip Keyframes > Time Remapping > Speed**.
2. **Cmd-click** (Windows **Ctrl-click**) the speed line at takeoff and landing. Drag the middle band down to **50%** and the outer bands up to **200%**.

![Open the speed keyframe into a ramp](./assets/speed-transition.svg)

3. Drag one half of each split speed keyframe horizontally to open a **6–10 frame** transition. Keep a flat section through the top of the jump.
4. Select a transition and bend its blue Bézier handles toward horizontal at both ends. Widen the transition for a gentler rate change. Moving the entire keyframe shifts the timing.
5. Mark **I / O** around the ramp and use **Sequence > Render In to Out**. Recheck the apex against the music after each speed change. Linked audio keeps its own speed.

![Ease into and out of the jump](./assets/ramp.svg)
