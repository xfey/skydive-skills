---
name: capcut-stabilize-handheld
title: "Stabilization modes and crop control"
description: "Compare Minimum cut, Recommended and Most stable by retained framing, residual shake and edge distortion."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [Stabilize, Minimum cut, Recommended, Most stable, crop]
sources:
  - title: "How to Stabilize Videos in CapCut PC (EASY) · App Tutor"
    url: "https://www.youtube.com/watch?v=vQPZ1aRuf0Q"
  - title: "剪映視頻防抖處理‖高清畫質‖視頻降噪的操作技巧‖【剪映教學27】‖鑫創知識庫 · 鑫創知識庫"
    url: "https://www.youtube.com/watch?v=67qx15dLRcE"
---

# Stabilization modes and crop control

Stabilization crops the frame to compensate for camera motion. Separate deliberate moves from shake so each interval can use its own correction.

1. Split with **Cmd+B** (Windows **Ctrl+B**) where the motion pattern changes. Reset additional **Scale** adjustments while evaluating the available margins.

2. Enable `Video > Basic > Stabilize`. Try **Minimum cut** first when framing is tight. Wait for analysis to finish before comparing modes.

![Illustrative retained areas as stabilization gets stronger](./assets/comparison.svg)

3. If shake remains, try **Recommended**, then **Most stable** where margins allow. Compare straight edges during motion for bending or wobble.

4. Disable stabilization on deliberate motion if it introduces a reverse pull. At joins, use **Scale** on the wider shot to match the adjacent crop.
