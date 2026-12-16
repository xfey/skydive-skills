---
name: capcut-foreground-mask-wipe
title: "线性蒙版转场与边缘跟随"
description: "在镜头重叠区给蒙版边界打关键帧，用反转、旋转和羽化控制揭示方向及边缘过渡。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [遮挡转场, 线性蒙版, 关键帧, 羽化, 运镜]
sources:
  - title: "剪映创作课堂"
    url: "https://www.capcut.cn/learning"
  - title: "学好蒙版必会5大技巧，剪映蒙版关键帧联合运用 · 哔哩哔哩"
    url: "https://www.bilibili.com/video/BV1bUkoYREWn/"
  - title: "Smooth Masking Transition in CapCut PC · Rebecca Sun"
    url: "https://www.youtube.com/watch?v=wU0mOy7kfLw"
  - title: "Show One Moving Detail with a Mask in CapCut"
    url: "https://www.capcut.com/resource/show-one-moving-detail-with-a-mask-still-and-motion-layering-in-capcut"
---

# 线性蒙版转场与边缘跟随

线性蒙版在分界线一侧显示上层画面。给蒙版位置打点可跟随前景边缘，同时保持素材构图不动。

1. 出场片段 A 放主轨，入场片段 B 放上轨。两段重叠时长与边缘移动时长一致，例如 **12 帧**。
2. 在 B 打开 `画面 > 蒙版 > 线性`。从左向右揭示时，将边界旋转 **90°**，用 **反转** 让左侧显示 B。把蒙版边界移到起始画边外。

![两段素材的重叠范围决定可用转场时长](./assets/overlap.svg)

3. 在起点点 `蒙版 > 位置` 旁的菱形。第 **6 帧** 拖蒙版控制柄贴合前景后沿，第 **12 帧** 移出另一侧画边。拖动整段画面会改变构图。
4. 边缘变速处加中间点，倾角变化时给 **旋转** 打点。将 **羽化** 过渡带收在遮挡区域内，避免双影。

![蒙版沿前景后缘移动，逐渐露出 B](./assets/wipe.svg)
