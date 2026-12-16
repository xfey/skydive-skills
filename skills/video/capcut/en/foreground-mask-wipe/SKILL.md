---
name: capcut-foreground-mask-wipe
title: "Hide a scene change behind a passing post"
description: "Animate a straight mask edge across an overlap and match it to a foreground object frame by frame."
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

# Hide a scene change behind a passing post

Use a shot where a post crosses **left to right**. Reveal the incoming shot in the space the post has already passed.

1. Keep outgoing shot A on the main track. Start B above it as the post enters and overlap the shots for the full crossing, for example **12 frames**.
2. On B choose `Video > Mask > Horizontal` (the straight split mask). Rotate the line **90°** to stand upright. Use **Invert** if needed so B shows on the **left**. Drag the line just off the left edge.

![The two shots overlap for the duration of the crossing](./assets/overlap.svg)

3. Add a keyframe beside **Position** in the Mask panel here. At frame **6** put the line just inside the post’s trailing edge. At frame **12** move it past the right edge. Drag the mask handle to keep the incoming scene stationary.
4. If the post accelerates, add correction points halfway between the existing keys. Keyframe **Rotate** to follow a tilt and keep the **Feather** band narrower than the post to prevent a double image.

![The left side reveals B as the mask follows the post](./assets/wipe.svg)
