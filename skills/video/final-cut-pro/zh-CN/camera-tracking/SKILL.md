---
name: final-cut-pro-camera-tracking
title: "MotionVFX 三维摄像机追踪与字幕锚定"
description: "把分析得到的摄像机运动传给兼容的三维字幕。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "13+"
category: video
lang: zh-CN
os: [macos]
tags: ["mTracker 3D", "拷贝追踪", "MotionVFX"]
sources:
  - title: "Apple · mTracker 3D"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver0d7876975/mac"
  - title: "Apple · 浏览和下载 MotionVFX 效果"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver6962d0413/mac"
  - title: "Apple · MotionVFX 介绍"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver2e682ec27/mac"
---

# MotionVFX 三维摄像机追踪与字幕锚定

Final Cut Pro 13 内建的 MotionVFX 浏览器需订阅 Apple 创作坊。摄像机平移可为自由移动分析提供深度线索。

1. 按 **⌥⇧5** 打开 MotionVFX，在“工具”下下载 mTracker 3D 并拖到一个连续镜头。

2. 在“视频检查器 > mTracker 3D > 移动”中，平移加旋转用“自由”，固定位置旋转用“三脚架”。

![将追踪数据传给字幕，追踪、拷贝追踪、粘贴追踪、锚定](./assets/diagram.svg)

3. 点按“追踪”，完成后点按“拷贝追踪”。从 mTracker 3D 字幕中选择兼容元素，在所需起点连接到镜头上方。

4. 选择新增字幕，在检查器点按“粘贴追踪”。启用检视器十字线，点按画面中需要的锚定位置。
