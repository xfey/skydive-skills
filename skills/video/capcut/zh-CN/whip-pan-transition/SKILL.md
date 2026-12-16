---
name: capcut-whip-pan-transition
title: "甩镜转场的水平位移与方向控制"
description: "用同向横移衔接前镜加速和后镜减速，只在切口附近加模糊。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [甩镜转场, 方向模糊, 横移, 位置关键帧, 运镜]
sources:
  - title: "How to Add Keyframes in CapCut PC (2025) – Complete Guide"
    url: "https://www.capcut.com/resource/how-to-add-keyframes-in-capcut"
  - title: "CAPCUT PC EDITING: How to Use Whip Pan Directional Blur Transitions in CapCut PC · TONGTIPS"
    url: "https://www.youtube.com/watch?v=EDPvfDqv4OA"
  - title: "剪映‖關鍵幀～運鏡‖怎樣用剪映關鍵幀做鏡頭拉動‖畫面推進拉遠【剪映專業版24】 · 鑫創知識庫"
    url: "https://www.youtube.com/watch?v=eUs9_wNy974"
---

# 甩镜转场的水平位移与方向控制

向右甩镜时两段画面都向左移。出场末帧 X 取负值，入场首帧 X 取正值。向左甩镜时将两段符号同时反转。

1. 把两段居中的 1920 × 1080 素材硬切相接，在 `画面 > 基础 > 位置大小` 都设 **缩放 120%**，左右各有 192 像素余量。

2. 以 B 首帧为零，在 A 的 **−6、−3、−1 帧** 给 **位置 X** 设 **0、−35、−175**，Y 保持不变。

![切口两侧横向位置曲线均向下](./assets/curve.svg)

3. B 的 **0、2、5 帧** 设 **+175、+35、0**。只把 B 的正负号颠倒会变成回弹。

4. 在 `特效 > 画面特效` 搜方向模糊，选横向效果，切口前后各盖两帧。静止区也变模糊时缩短特效条。
