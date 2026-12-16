---
name: capcut-three-panel-split
title: "Split screens with Rectangle and Mirror masks"
description: "Set fixed panel boundaries and adjust framing independently inside each panel."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [split screen, Mirror, Rectangle, triptych, mask]
sources:
  - title: "How to Create a Split Screen Using Masks in CapCut PC · Rebecca Sun"
    url: "https://www.youtube.com/watch?v=pzO7P5SW-Js"
  - title: "剪映电脑版－蒙版+层 制作多屏拼接播放的效果 · 桃李芬芳"
    url: "https://www.youtube.com/watch?v=18ac4TB_4cM"
  - title: "剪映电脑版入门 - 蒙版 矩形蒙版和镜面蒙版的基础用法 · 桃李芬芳"
    url: "https://www.youtube.com/watch?v=uO5Z1gOj5F0"
---

# Split screens with Rectangle and Mirror masks

**Rectangle** defines four edges. **Mirror** keeps a strip between two parallel lines. For equal thirds on a 1920 × 1080 canvas put the seams **640** and **1280 px** from the left.

1. Stack three clips and align their start frames. Leave the center clip full width on the main track to cover seams. Mute duplicate audio.

2. On the left overlay set `Video > Basic > Position` for the desired framing. Apply `Video > Mask > Rectangle` to retain the left 640 pixels from top to bottom.

![Base and two overlays forming equal thirds](./assets/comparison.svg)

3. On the right take use **Mirror**. Rotate the parallel boundaries until vertical, then adjust the strip to cover only the right third. Set both masks’ **Feather** to zero.

4. For movement within a fixed panel, first right-click **Create compound clip**. Apply the mask to the compound and animate **Position** on the clip inside.

![One shot and three aligned panels](./assets/before-after.png)
