---
name: capcut-compound-clip-zoom
title: "Compound clips and eased transform keyframes"
description: "Nest synchronized video and graphics, then match Scale and Position curves on the compound clip."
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

# Compound clips and eased transform keyframes

An outer transform scales and moves every nested layer together. Double-click the compound to adjust an individual layer without changing the outer animation.

1. Align the video and overlays. Select only the layers that should move together, then right-click **Create compound clip**. Leave screen-fixed elements outside.
2. Select the compound. In `Video > Basic > Transform`, click the **Scale** and **Position** diamonds. Start centered at **100%**. Advance **15 frames**, set **125%** and reposition the framing anchor in the player.

![Nested layers share a transform while fixed captions stay outside](./assets/compound.svg)

3. Right-click the compound clip and choose **Show keyframe animation** (some versions show **Show variable speed animation**). Expand **Show keyframe graphs**, select the Scale interval and choose `Preset curves > Ease out`.
4. Apply the same curve to each animated Position axis. A flatter end slows the change. Mismatched easing between position and scale can cause lateral drift.

![Equal end values with different travel at the halfway frame](./assets/easing.svg)
