---
name: capcut-seamless-video-loop
title: "Seamless video loops with an internal crossfade"
description: "Swap the two halves of a moving texture and dissolve the mismatched ends inside the loop."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [seamless loop, opacity, crossfade, Reverse, background]
sources:
  - title: "How to Loop a Video Smoothly in CapCut Desktop in 2026 · The Question Station"
    url: "https://www.youtube.com/watch?v=CYsvQo9CCTA"
  - title: "How to Make a Smooth Reverse Edit in CapCut PC | Easy Tutorial · Shayan"
    url: "https://www.youtube.com/watch?v=k5XlAhzZqWI"
  - title: "剪映电脑版入门 - 视频的定格，镜像，倒放 · 桃李芬芳"
    url: "https://www.youtube.com/watch?v=NFnef1pifoo"
---

# Seamless video loops with an internal crossfade

Splitting and swapping the halves puts two consecutive source frames at the loop boundary. The original endpoints then overlap inside the loop, where opacity can blend them.

1. Mute or separate source audio. Split a continuous clip at its midpoint with **Cmd+B** (Windows **Ctrl+B**). For a six-second selection, the first half A and second half B each last three seconds.

2. Move B to zero on the main track. Place A above it starting at **2.5 s** so the two overlap for half a second. Keep A’s original last frame intact.

![The internal blend leaves consecutive frames at the outer boundary](./assets/tracks.svg)

3. On A use `Video > Basic > Blend > Opacity`. Set **0%** at its start and **100%** by B’s last frame. Let B stay opaque underneath.

4. Select both layers, right-click **Create compound clip** and place two copies end to end. For bidirectional motion, an alternative is to append a **Reverse** copy of the source and trim duplicate endpoint frames.
