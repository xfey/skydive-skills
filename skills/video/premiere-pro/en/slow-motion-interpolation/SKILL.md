---
name: premiere-pro-slow-motion-interpolation
title: "Speed/Duration: Frame Sampling, Frame Blending and Optical Flow"
description: "Calculate one-to-one frame playback and select a time interpolation method for constant retiming."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["Speed/Duration", "Optical Flow", "frame sampling", "slow motion"]
sources:
  - title: "Change clip speed and duration in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/change-clip-speed/change-clip-speed-using-the-speedduration-option.html"
  - title: "Apply time interpolation methods in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/change-clip-speed/apply-time-interpolation-methods-to-adjust-clip-speed.html"
  - title: "Change clip frame rate in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/modify-clip-properties/change-the-frame-rate-of-a-clip.html"
  - title: "Render sequence sections in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/render-and-export/render-sequences-for-playback/render-a-section-of-a-sequence.html"
  - title: "Slow Motion, Speed Ramps and Freeze Frames | Premiere Pro Tutorial — Premiere Gal"
    url: "https://premieregal.com/blog/2018/3/28/slow-motion-speed-ramps-and-freeze-frames-premiere-pro-tutorial"
---

# Speed/Duration: Frame Sampling, Frame Blending and Optical Flow

To display every source frame once, use speed = sequence fps ÷ interpreted source fps × 100%. At 60 fps in a 24 fps sequence this gives 40%.

1. Select a timeline clip and press **Cmd+R** (Windows **Ctrl+R**) for **Clip > Speed/Duration**. With values linked, new duration = old duration ÷ speed factor, so 2 seconds at 40% becomes 5 seconds.

2. Enable **Ripple Edit (shift trailing clips)** to move subsequent edits. **Time Interpolation > Frame Sampling** repeats or skips whole frames.

![120 recorded frames at two speeds](./assets/duration.svg)

3. **Frame Blending** mixes adjacent frames and may leave ghost edges. **Optical Flow** estimates motion and synthesizes intermediate frames, with possible warping at occlusions.

4. Mark **I / O** around the retimed region and choose **Sequence > Render In to Out**. Step with **← / →** to compare repeated frames, blends and synthesized edges.

5. **Modify > Interpret Footage** changes the source rate across uses. If already interpreted at sequence fps, 100% clip speed gives one-to-one playback.

![Four output frames at half speed](./assets/sampling.svg)
