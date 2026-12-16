---
name: capcut-compound-clip-zoom
title: "Ease a compound clip into a close-up"
description: "Nest a shot, arrow and label, then shape Scale and Position graphs so the callout lands with the zoom."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [compound clip, keyframe graphs, ease out, zoom, motion]
sources:
  - title: "How to Use Ease Out in CapCut for Smooth Keyframe Animation"
    url: "https://www.capcut.com/resource/how-to-use-ease-out-in-capcut-keyframes"
  - title: "CapCut PC Keyframe Graphs · Tongbos_EN"
    url: "https://www.youtube.com/watch?v=nVwTWbqaZJ8"
  - title: "剪映专业版复合片段可以直接编辑了 · 哔哩哔哩"
    url: "https://www.bilibili.com/video/BV1R1421r7Eb/"
---

# Ease a compound clip into a close-up

Use one outer transform to push in on a labeled product. The label keeps its distance from the product in the original composition.

1. Align the shot, arrow and label. Select all three and right-click **Create compound clip**. Leave music and any screen-fixed captions outside.
2. At the start of the push, open `Video > Basic > Transform` and click the diamonds for **Scale** and **Position**. Start at **100%**, centered. Move forward **15 frames**, set **125%** and drag the product toward center.

![Nested artwork shares a transform while captions stay outside](./assets/compound.svg)

3. Right-click the compound clip and choose **Show keyframe animation** (some versions show **Show variable speed animation**). Expand **Show keyframe graphs**, select the Scale interval and choose `Preset curves > Ease out`.
4. Apply the same easing to each animated Position axis. A steep start and flat finish slow the landing. If the product swings sideways, check for a linear Position segment paired with eased Scale.

![Equal end values with different travel at the halfway frame](./assets/easing.svg)
