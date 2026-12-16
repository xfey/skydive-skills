---
name: premiere-pro-slow-motion-interpolation
title: "Choose frame sampling or Optical Flow for slow motion"
description: "Calculate a native slow-motion rate and render an interpolated version to check for motion artifacts."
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

# Choose frame sampling or Optical Flow for slow motion

A 60 fps source can play every captured frame once on a 24 fps timeline at **24 ÷ 60 = 40%**.

1. Select a two-second video-only take on the timeline. Open **Clip > Speed/Duration** with **Cmd+R** (Windows **Ctrl+R**). Leave speed and duration linked and enter **40%** for five seconds.
2. Choose **Time Interpolation > Frame Sampling**. Enable **Ripple Edit (shift trailing clips)** if the following shots should move three seconds later.

![120 recorded frames at two speeds](./assets/duration.svg)

3. For a slower **20%** version, each second of output has only 12 original frames. Try **Optical Flow** to synthesize in-between positions on clean motion.
4. Bracket the move with **I / O** and choose **Sequence > Render In to Out**. Step through crossing limbs and fence lines with **← / →** after rendering.
5. If outlines bend, compare **Frame Blending** for mild ghosting or return to **Frame Sampling** for sharp repeated frames. For silent originals interpreted at 24 fps via **Modify > Interpret Footage**, leave clip speed at 100%.

![Four output frames at half speed](./assets/sampling.svg)
