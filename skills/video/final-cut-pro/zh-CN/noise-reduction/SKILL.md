---
name: final-cut-pro-noise-reduction
title: "视频降噪与细节保留"
description: "在增强对比度前控制噪声与边缘清晰度。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["降噪", "清晰度", "效果顺序"]
sources:
  - title: "Apple · 视频降噪"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver7d031487b/mac"
  - title: "Apple · 更改片段效果顺序"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver761c7810/mac"
  - title: "Apple · 管理渲染文件"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver68a8c250/mac"
---

# 视频降噪与细节保留

降噪需要分析画面。过强的平滑会抹掉锐化无法恢复的纹理。

1. 选中镜头，按 **⌘5** 应用“视频效果 > 基本 > 降噪”。待分析完成后再调数量。

2. 在视频检查器中将“降噪”拖到锐化和对比效果上方。检视器缩放设为 100% 观察像素纹理。

![同一边缘的三种状态，原始、降噪后、过度平滑](./assets/diagram.svg)

3. 观察暗部平坦区域，逐步提高“数量”。在高反差边缘单独调整“清晰度”。亮边提示锐化过度。

4. 按 **⌃R** 渲染所选部分。播放时切换效果，区分跳动噪声和稳定细纹。
