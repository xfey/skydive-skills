---
name: capcut-freeze-cutout-reveal
title: "Freeze frames and cutout transitions"
description: "Animate a first-frame cutout over the previous clip, then match its final transform to the incoming video."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [freeze frame, cutout transition, Auto removal, match cut, keyframes]
sources:
  - title: "How to Freeze Frame a Video in CapCut"
    url: "https://www.capcut.com/resource/how-to-freeze-frame-a-video-in-capcut"
  - title: "Smooth Freeze Cutout Transition in CapCut PC · Rebecca Sun"
    url: "https://www.youtube.com/watch?v=UEKjzDNIwok"
  - title: "剪映人物定格出场动画 · 哔哩哔哩"
    url: "https://www.bilibili.com/video/BV15G411M7Wy/"
---

# Freeze frames and cutout transitions

The first source frame supplies both the still and the opening video frame. The still’s length controls the animation duration without changing the cut.

1. Place B directly after A. Copy B with **Cmd+C** (Windows **Ctrl+C**). Move beyond the edit and paste with **Cmd+V** (Windows **Ctrl+V**). On its first frame click **Freeze** in the timeline toolbar. Keep only the generated still from that copy.
2. Trim the still to **10 frames**. Place it above the last 10 frames of A, ending exactly where B starts. Use `Video > Remove BG > Auto removal` on the still.

![A frozen copy of B ends where live B begins](./assets/bridge.svg)

3. On the **last visible frame** of the still, match B’s **Scale** and **Position** in `Video > Basic` and add both keyframes. Keep the crop identical.
4. Return to the first still frame and move the cutout outside the canvas. Try **90%** of its final scale. Step across the cut with **← / →** to compare source frame, crop and transform.

![Match the final transform first, then offset the starting position](./assets/poses.svg)
