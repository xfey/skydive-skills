---
name: premiere-pro-freeze-frame-hold
title: "Frame Hold: Fixed Frames and Time Remapping"
description: "Select a reference frame for an entire clip or insert a zero-speed interval between moving frames."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["frame hold", "time remapping", "freeze frame", "speed"]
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

# Frame Hold: Fixed Frames and Time Remapping

**Frame Hold Options** uses one frame throughout the clip. **Time Remapping** keeps a variable-length hold inside one continuous edit.

1. Expand the video track and right-click **Show Clip Keyframes > Time Remapping > Speed**. Step with **← / →** to the frame to hold.

2. **Cmd-click** (Windows **Ctrl-click**) the speed line there. Pull the keyframe down to **0%**. Hold **Option+Cmd** (Windows **Alt+Ctrl**) and drag the speed keyframe to the right to create a hold.

![Zero speed holds one source frame](./assets/hold.svg)

3. Hold duration in seconds equals the width of the **0%** span in frames divided by sequence fps. At 24 fps a 12-frame hold lasts half a second.

4. Adjust the hold boundary to change duration. Allow room at the clip tail for resumed motion. Linked audio retains its playback speed.

5. To freeze the whole clip, choose **Clip > Video Options > Frame Hold Options**. Enable **Hold On** and choose **In Point**, **Out Point** or a specific source timecode.

![Hold interval and resumed playback](./assets/label.svg)
