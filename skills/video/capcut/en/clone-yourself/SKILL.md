---
name: capcut-clone-yourself
title: "Split-screen cloning with a feathered mask"
description: "Align two locked-camera takes, isolate complementary regions and use a masked freeze to extend one layer."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [clone yourself, Horizontal, Feather, Freeze, split screen]
sources:
  - title: "How To CLONE YOURSELF in CapCut PC (Just 3 MINUTES) · Joey Edits"
    url: "https://www.youtube.com/watch?v=sq_-3ZbmQxM"
  - title: "剪映教学 | 如何剪出分身术 | 简单易学 | 手把手教你 · vilkiewong"
    url: "https://www.youtube.com/watch?v=mAhbDjI6zY0"
  - title: "剪映蒙版的原理‖呈現三種影片效果‖綫性蒙版‖電腦版剪映‖剪映教學‖剪映專輯8#剪映蒙版 · 鑫創知識庫"
    url: "https://www.youtube.com/watch?v=Q2MIv3Xjb0M"
---

# Split-screen cloning with a feathered mask

Matched framing, focus and exposure allow two takes to share a seam. Choose a background region clear of moving subjects and shadows in both takes.

1. Place A on the main track and B above. Reduce `Video > Basic > Blend > Opacity` on B to **50%**. Align fixed background features and timing, then restore **100%**.

2. On B select `Video > Mask > Horizontal`. Rotate the boundary to follow the seam. **Invert** swaps the visible side without changing the line position.

![Two aligned takes with a fixed feathered boundary](./assets/comparison.svg)

3. Increase **Feather** until the seam disappears. If a moving edge becomes translucent, reduce feather or keyframe the mask away from the edge during that interval.

4. To extend a static region, click **Freeze** on a spare copy, trim the still to the gap and match the original layer’s mask and transform. Mute overlapping duplicate audio.

![Single source and masked split-screen composite](./assets/before-after.png)
