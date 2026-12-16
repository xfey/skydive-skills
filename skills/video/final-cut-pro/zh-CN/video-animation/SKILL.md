---
name: final-cut-pro-video-animation
title: "视频动画曲线与关键帧时序"
description: "改变关键帧位置和帧间过渡曲线。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["视频动画", "关键帧", "缓动"]
sources:
  - title: "Apple · 添加视频效果关键帧"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver8e3f20ea/mac"
  - title: "Apple · 修改关键帧群组"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/veraca9b445e/mac"
  - title: "Apple · 调整效果曲线"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver8e3f1f04/mac"
---

# 视频动画曲线与关键帧时序

检查器用于输入精确数值，视频动画编辑器用于安排各次变化的时间。

1. 选中片段并按 **⌘4** 打开视频检查器。点按参数旁的菱形，移动播放头再改变数值以生成下一个关键帧。

2. 选择“片段 > 显示视频动画”（**⌃V**）。展开“不透明度”等参数，按住 **⌥** 点按线条添加关键帧。

![相同的时长与端点，线性、缓慢移入和移出](./assets/diagram.svg)

3. 水平拖点改时间，垂直拖点改数值。按住 **⌘** 垂直拖动可微调。折叠的通道只能调时间。

4. 按住 **⌘** 拖动两点间的线条可弯曲曲线，或按住 **⌃** 点按线段选择曲线。“线性”匀速变化，“缓慢移入和移出”在两端减速。
