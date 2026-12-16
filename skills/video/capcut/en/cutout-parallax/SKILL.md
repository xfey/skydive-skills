---
name: capcut-cutout-parallax
title: "Custom cutouts and layered parallax"
description: "Refine a custom cutout, fill the background hole and move the two depth planes at different speeds."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [parallax, Custom removal, photo animation, keyframes, depth]
sources:
  - title: "CapCut PC Pro Custom Removal: Cut Out Any Object Like a Pro! · Creative Suite Tutorials"
    url: "https://www.youtube.com/watch?v=OT1NWJejWgg"
  - title: "剪映抠像完整教程！智能、自定义、色度抠像三种方法一次全搞懂 · 数字丛林"
    url: "https://www.youtube.com/watch?v=bs8-4bkpsPg"
  - title: "How to Create Stunning 3D Parallax Effect in CapCut PC · Simply Put"
    url: "https://www.youtube.com/watch?v=VVcwPKiTrfQ"
  - title: "CapCut 2.5D Parallax Effect Tutorial (PC) | Turn Any Photo Into 3D · CapCutt Tutorials"
    url: "https://www.youtube.com/watch?v=Owq0gTLYYig"
---

# Custom cutouts and layered parallax

Parallax comes from different rates of change on foreground and background layers. Keep both layers aligned at the start and leave room for the fastest move.

1. Stack aligned copies. On the upper clip use `Video > Remove BG > Custom removal`. Select the foreground with **Smart brush** and remove unwanted interior areas with the eraser.

2. Hide the cutout. Replace the lower image with a matching empty view or use **AI remove** on the lower subject. Check that no outline survives when the foreground moves.

![The foreground grows faster than the clean background](./assets/tracks.svg)

3. In `Video > Basic` keyframe background **Scale** from **105% to 110%** over three seconds. On top go from **100% to 116%** with the same start and end times.

4. On a 1080p canvas try a final foreground offset of **25 px**. Keyframe **Position** along with Scale to keep any required contact point stationary.
