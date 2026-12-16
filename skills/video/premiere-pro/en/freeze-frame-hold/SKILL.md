---
name: premiere-pro-freeze-frame-hold
title: "Hold one action frame and resume the same shot"
description: "Create a variable-length freeze inside Time Remapping and compare it with holding a full cutaway."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["freeze frame", "time remapping", "frame hold", "callout"]
sources:
  - title: "Freeze frames in clips using Time Remapping in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/organize-media/file-organization/freeze-a-frame-for-a-portion-of-a-clip-using-time-remapping.html"
  - title: "Freeze video frames in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/change-clip-speed/freeze-a-video-frame-for-the-duration-of-a-clip.html"
  - title: "Change clip speed with Time Remapping in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/change-clip-speed/change-clip-speed-and-duration-using-time-remapping.html"
  - title: "Slow Motion, Speed Ramps and Freeze Frames | Premiere Pro Tutorial — Premiere Gal"
    url: "https://premieregal.com/blog/2018/3/28/slow-motion-speed-ramps-and-freeze-frames-premiere-pro-tutorial"
---

# Hold one action frame and resume the same shot

Freeze a product reveal for 12 frames to read a label, then continue the turn from the same angle.

1. Expand the picture track. Right-click the clip, choose **Show Clip Keyframes > Time Remapping > Speed** and step to a sharp frame with **← / →**.
2. **Cmd-click** (Windows **Ctrl-click**) the speed line there. Pull the keyframe down to **0%**. Hold **Option+Cmd** (Windows **Alt+Ctrl**) and drag the speed keyframe to the right to create a hold.

![Zero speed holds one source frame](./assets/hold.svg)

3. Make the **0%** span 12 frames wide. At 24 fps this adds half a second. The speed bands on both sides should remain at **100%**.
4. Fit the V2 label to the flat span. Step past its end and extend the shot’s Out if the resumed action runs out of room. Keep live sync sound separate.
5. For a separate still covering the whole clip, mark the desired source In and use **Clip > Video Options > Frame Hold Options > Hold On > In Point**.

![Align the callout to the hold](./assets/label.svg)
