---
name: premiere-pro-warp-stabilizer-tuning
title: "变形稳定器：运动模型、平滑度与自动缩放"
description: "选择稳定方法，根据残余运动、裁切量与几何变形调整稳定强度。"
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: zh-CN
os: [macos, windows]
tags: ["变形稳定器", "手持", "子空间变形", "自动缩放"]
sources:
  - title: "在 Premiere 中使用变形稳定器稳定抖动素材 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/commonly-used-effects/stabilize-shaky-footage-using-warp-stabilizer.html"
  - title: "在 Premiere 中调整变形稳定器设置 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/add-video-effects/commonly-used-effects/warp-stabilizer-settings.html"
  - title: "在 Premiere 中管理嵌套序列 | Premiere"
    url: "https://helpx.adobe.com/cn/premiere/desktop/edit-projects/edit-nested-sequences/about-nested-sequences.html"
---

# 变形稳定器：运动模型、平滑度与自动缩放

运动模型决定画面允许哪些变形，取景选项决定如何显示或隐藏移动边界。

1. 先修到一段连续运动。素材尺寸和序列不符时，右键**嵌套**，在外层稳定。按 **Shift+7**，把**视频效果 > 扭曲 > 变形稳定器**拖到镜头上。

2. 分析完成后按 **Shift+5** 打开**效果控件**。设**结果 > 平滑运动**，**平滑度**从 **5–10%** 起。接近固定机位时才试**无运动**。

![选择运动模型](./assets/methods.svg)

3. **方法 > 位置**只平移画面。**位置、缩放、旋转**增加整体变换。**透视**调整整个平面，**子空间变形**可局部变形，也可能弯曲直线。

4. 选**取景 > 仅稳定**显示移动边界。**稳定、裁剪、自动缩放**会填满画面。缩放 120% 时，每个方向约保留原尺寸的 83%。

5. 降低平滑度，或把**高级 > 更少裁剪 ↔ 更多平滑**移向少裁剪。若延长了源范围，重新点**分析**纳入新增帧。

![缩放越大，保留视野越小](./assets/crop.svg)
