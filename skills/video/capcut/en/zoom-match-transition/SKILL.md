---
name: capcut-zoom-match-transition
title: "Zoom match cuts with Scale and Position"
description: "Use a semitransparent reference frame to align two clips and carry zoom direction across the cut."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [zoom transition, match cut, Scale, Position, opacity]
sources:
  - title: "CapCut PC | Smooth Zoom Transitions Tutorial · ShadyEditZ"
    url: "https://www.youtube.com/watch?v=glAiTOz9f4E"
  - title: "剪映無縫轉場三種實用技巧‖電腦版剪教學10‖一步步教你如何製作無縫轉場的效果‖曡化轉場‖蒙版+關鍵幀轉場‖不透明度+關鍵幀轉場‖鏡面蒙版轉場‖教學影片‖剪輯軟體‖ · 鑫創知識庫"
    url: "https://www.youtube.com/watch?v=5RGju1O6BiE"
  - title: "How to Add Keyframes in CapCut PC (2025) – Complete Guide"
    url: "https://www.capcut.com/resource/how-to-add-keyframes-in-capcut"
---

# Zoom match cuts with Scale and Position

Match the apparent size and center of a common feature. The clips can have different **Scale** values because each percentage is relative to its own source.

1. Count B’s first frame as zero. On A open `Video > Basic > Transform` and keyframe **Scale** at **100%, 108%, 140%** on frames **−7, −4, −1**. Use **Position** at the same frames to hold the anchor steady.

2. On a spare copy of A use **Freeze** at the final frame. Match the final crop and transform. Place the still above B’s start and set `Blend > Opacity` to **50%**.

![Clip scales in percent, separated at the matching frame](./assets/curve.svg)

3. On B’s first frame adjust **Position** to align the anchors. For a continuous zoom in, scale the target slightly larger than the reference. Keyframe both values and remove the guide.

4. If B starts at **110%**, try **133%** at frame **3** and **138%** at **6**. Smaller changes over equal intervals ease the zoom to a stop. Correct drift on the corresponding Position keys.
