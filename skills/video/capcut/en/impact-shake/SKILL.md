---
name: capcut-impact-shake
title: "Camera shake with decaying position keyframes"
description: "Alternate position offsets on an oversized clip and return the camera to rest within eight frames."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [camera shake, impact, Position, keyframes, overscan]
sources:
  - title: "How to Add Keyframes in CapCut PC (2025) – Complete Guide"
    url: "https://www.capcut.com/resource/how-to-add-keyframes-in-capcut"
  - title: "How to Add Handheld Camera Shake in CapCut PC · Power and Profit"
    url: "https://www.youtube.com/watch?v=qRf6ouPcJDk"
  - title: "剪映入门教程：关键帧的4个使用技巧，让你的视频更高级 ·  自媒体人佬王"
    url: "https://www.youtube.com/watch?v=Dtx2h9ALyR8"
---

# Camera shake with decaying position keyframes

Alternate positive and negative offsets around the starting position. Offset size controls amplitude, keyframe spacing controls frequency and progressively smaller offsets damp the movement.

1. Mark the peak with **M**. On a centered 1920 × 1080 clip use `Video > Basic > Transform` to set **Scale 106%**. This allows about 32 px of vertical travel in either direction.

2. Add a **Position** key one frame before the marker at **(0, 0)**. Set **(8, 24)** on the marker and **(−5, −15)** one frame later.

![Y offsets decay from 24 pixels to rest over eight frames](./assets/curve.svg)

3. At **+3, +5 and +8** frames use **(3, 8), (−2, −4), (0, 0)**. Keep the first interval linear. Widen the final interval for a slower return.

4. If the shot already has a move, create a compound clip first and shake its outer transform. Leave subtitles outside so they stay still.
