---
name: final-cut-pro-360-reframe
title: "在平面项目中重构 360° 视频"
description: "在球面画面中为虚拟视角制作动画，输出标准视频。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["360° 视频", "方向", "视野"]
sources:
  - title: "Apple · 将 360 度片段添加到标准项目"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verf6c81c24e/mac"
  - title: "Apple · 重定 360 度视频方位"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver4c4f3b4e4/mac"
  - title: "Apple · 添加视频效果关键帧"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver8e3f20ea/mac"
---

# 在平面项目中重构 360° 视频

项目的投影方式决定观众能否环视。标准项目只渲染选定的视窗。

1. 将已识别的 360° 片段加入标准项目。按 **⌘4** 打开“视频检查器 > 方向 > 映射”，选“正常”以保持直线。

2. 用“倾斜”“平移”“转动”指定方向并校平。加大“视野”可显示更多球面区域。16:9 项目的正常映射上限为 125°。

![两种视野范围，窄视野、宽视野、相机](./assets/diagram.svg)

3. 为方向参数添加关键帧。向前移动播放头，改变视角，按 **⌃V** 在视频动画中调整运动时序。

4. 选“小小星球”可将整个球面映射到平面。需交付可环视视频时，使用 360° 项目并调整“重定方位”。
