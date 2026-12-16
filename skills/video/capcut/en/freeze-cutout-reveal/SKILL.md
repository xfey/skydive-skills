---
name: capcut-freeze-cutout-reveal
title: "Bring in a frozen cutout before the cut"
description: "Animate a cutout of the next shot’s first frame over the outgoing shot and match it to live motion."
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

# Bring in a frozen cutout before the cut

Let the person from shot B slide over A just before the scene changes. On the cut, the background switches and the person starts moving.

1. Place B directly after A. Copy B with **Cmd+C** (Windows **Ctrl+C**). Move beyond the edit and paste with **Cmd+V** (Windows **Ctrl+V**). On its first frame click **Freeze** in the timeline toolbar. Keep only the generated still from that copy.
2. Trim the still to **10 frames**. Place it above the last 10 frames of A, ending exactly where B starts. Use `Video > Remove BG > Auto removal` on the still.

![A frozen copy of B ends where live B begins](./assets/bridge.svg)

3. On the **last visible frame** of the still, match B’s **Scale** and **Position** in `Video > Basic` and add both keyframes. Keep the crop identical.
4. Go back to the first frame of the still. Drag it just offscreen below and set Scale to **90%** of its final value. If the person jumps at the cut, step across it with **← / →** and compare the pose and framing.

![Key the final pose first, then move the starting pose below the frame](./assets/poses.svg)
