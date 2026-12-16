---
name: capcut-foreground-mask-wipe
title: "用前景立柱做无缝遮挡转场"
description: "用线性蒙版跟随前景边缘，在立柱经过的位置逐帧露出下一镜。"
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

# 用前景立柱做无缝遮挡转场

选立柱从左向右经过镜头的素材。柱子走过的左侧逐渐露出第二个场景。

1. 出场镜头 A 放主轨，立柱刚入画时在上轨接入镜头 B。两段重叠时长等于立柱扫过画面的时间，例如 **12 帧**。
2. 选 B，打开 `画面 > 蒙版 > 线性`，将分界线旋转 **90°** 至竖直。若露出的是右侧，点 **反转** 让 B 显示在左侧。把分界线移到画面左边界外。

![两个镜头的重叠区与立柱横移时长一致](./assets/overlap.svg)

3. 点 **蒙版** 面板里 **位置** 旁的菱形，打起始关键帧。第 **6 帧** 把分界线贴进柱子左边缘，第 **12 帧** 移出画面右侧。拖蒙版控制点，保持 B 的画面位置不动。
4. 柱子突然加速时，在相邻关键帧中间补点修正。柱子倾斜就给 **旋转** 也打关键帧，**羽化** 范围控制在柱宽以内，避免两景重叠穿帮。

![蒙版贴住立柱后沿，左侧逐渐露出镜头 B](./assets/wipe.svg)
