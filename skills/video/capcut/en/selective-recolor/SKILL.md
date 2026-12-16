---
name: capcut-selective-recolor
title: "Selective HSL adjustment with a moving mask"
description: "Combine spatial masking and hue-range selection to isolate a color change from similar areas outside the mask."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [secondary correction, HSL, selective color, mask, hue]
sources:
  - title: "How to change color of things in CapCut PC - TRICKS · CapCut PC"
    url: "https://www.youtube.com/watch?v=DW_5ktJhJCA"
  - title: "别再只会基础调色!剪映蒙版+调色组合技，让视频质感翻倍! · 爱叨叨的老张"
    url: "https://www.youtube.com/watch?v=3G5VvSFuDK0"
  - title: "剪映电脑版 - 新增功能：钢笔蒙版 使用不规则形状的蒙版替换背景/调整素材中某一部分的颜色 · 桃李芬芳"
    url: "https://www.youtube.com/watch?v=Y3XTNYm8STk"
---

# Selective HSL adjustment with a moving mask

The mask defines where the upper copy is visible. HSL selects which colors change inside that region. Align both copies before applying either operation.

1. **Option-drag** (Windows **Alt-drag**) a copy straight up and mute it. In `Video > Mask`, use **Pen** for irregular contours or resize **Circle** for an oval region.

2. On the copy open `Adjust > HSL`. Pick the target range and temporarily lower **Saturation** to minimum. Gray outside the target reveals spill. Residual color inside may belong to an adjacent range.

![A saturation test exposes unwanted spill before recoloring](./assets/comparison.svg)

3. Restore saturation, adjust **Hue** and refine the neighboring range only where necessary. Add slight mask **Feather** for abrupt edges.

4. Keyframe mask position and size at direction changes. For large shape changes, split the upper copy with **Cmd+B** (Windows **Ctrl+B**) and redraw its path on the next segment.

![Local hue shift with the surrounding color preserved](./assets/before-after.png)
