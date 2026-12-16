---
name: capcut-optical-flow-slow-motion
title: "Smooth slow motion with Optical flow and Frame blending"
description: "Calculate the slowest speed that preserves unique frames and compare interpolation modes on moving edges."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [Smooth slow-mo, Optical flow, Frame blending, frame rate, interpolation]
sources:
  - title: "CapCut PC Optical Flow Tutorial: Smooth Slow Mo Method Explained · GraphixGrove"
    url: "https://www.youtube.com/watch?v=IRbqObj8ojI"
  - title: "剪映视频变速后卡顿？一键开启“智能补帧”光流法，慢动作也能丝滑流畅 · AI研习课堂"
    url: "https://www.youtube.com/watch?v=oLywjUpT3Fk"
  - title: "【剪映进阶课】常规变速和智能补帧 · 老张爱叨叨"
    url: "https://www.youtube.com/watch?v=RzH01uQDqjw"
---

# Smooth slow motion with Optical flow and Frame blending

Divide timeline fps by source fps to find the speed that yields one source frame per output frame. For **30 ÷ 60 = 0.5×**, slower playback requires repeated or interpolated frames.

1. Split out the action with **Cmd+B** (Windows **Ctrl+B**) before changing speed. In `Speed > Normal` set **0.25×**. A one-second source now occupies four seconds.

2. Enable `Smooth slow-mo > Optical flow`. This mode estimates motion between frames. Wait for processing, then inspect intermediate positions with **← / →**.

![Three ways to fill a missing middle frame](./assets/comparison.svg)

3. Compare **Frame blending**, which mixes adjacent frames. Double edges are typical of blending. Warped contours near overlapping objects indicate an optical-flow error.

4. For an interval with artifacts in both modes, split at its boundaries and return to **0.5×** without interpolation. Adjust the neighboring durations to preserve the end point.
