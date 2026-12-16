---
name: capcut-foreground-mask-wipe
title: "Horizontal mask transitions with position and feather controls"
description: "Keyframe the mask boundary across overlapping shots and control reveal direction, tilt and edge softness."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [mask transition, wipe, Horizontal, feather, keyframes]
sources:
  - title: "Show One Moving Detail with a Mask in CapCut"
    url: "https://www.capcut.com/resource/show-one-moving-detail-with-a-mask-still-and-motion-layering-in-capcut"
  - title: "Smooth Masking Transition in CapCut PC · Rebecca Sun"
    url: "https://www.youtube.com/watch?v=wU0mOy7kfLw"
  - title: "学好蒙版必会5大技巧，剪映蒙版关键帧联合运用 · 哔哩哔哩"
    url: "https://www.bilibili.com/video/BV1bUkoYREWn/"
---

# Horizontal mask transitions with position and feather controls

A straight mask reveals the upper shot on one side of its boundary. Animate the mask position to follow a foreground edge while keeping the underlying framing fixed.

1. Place the outgoing clip A on the main track and the incoming clip B above it. Overlap them for the duration of the edge movement, for example **12 frames**.
2. On B open `Video > Mask > Horizontal`. For a left-to-right reveal rotate the boundary **90°**. Use **Invert** so the left side shows B. Pull the mask just outside the starting edge.

![Clip overlap determines the available transition interval](./assets/overlap.svg)

3. Keyframe `Mask > Position` at the start. At frame **6** drag the boundary to the trailing edge of the foreground. At frame **12** move it clear of the opposite side. Use the mask handle to avoid moving the entire clip.
4. Add intermediate keys where the edge changes speed. Animate **Rotate** when its angle changes. Keep the **Feather** band inside the occluding area to prevent double images.

![Mask position reveals B behind the moving foreground edge](./assets/wipe.svg)
