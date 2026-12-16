---
name: final-cut-pro-surface-tracking
title: "MotionVFX 表面追踪与角定位"
description: "将替换图层贴合到透视变化的运动平面上。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "13+"
category: video
lang: zh-CN
os: [macos]
tags: ["mTracker 表面", "角定位", "MotionVFX"]
sources:
  - title: "Apple · 使用 mTracker 表面"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver478943837/mac"
  - title: "Apple · mTracker 表面控制"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/vera0c23ead3/mac"
  - title: "Apple · 浏览和下载 MotionVFX 效果"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver6962d0413/mac"
---

# MotionVFX 表面追踪与角定位

Final Cut Pro 13 通过 Apple 创作坊提供 MotionVFX 工具。mTracker 表面利用指定区域追踪平面。

1. 按 **⌥⇧5** 打开 MotionVFX 浏览器。在“工具”下载“mTracker 表面”并拖到镜头上。在检视器用“贝塞尔”画出区域。

2. 选择“追踪模式”，用“追踪器”向前或向后追踪。手动修正时，一点控制位置，两点增加旋转，四点可处理透视。

![对应四个角点，替换图层、追踪平面](./assets/diagram.svg)

3. 点按视频检查器中的放置区，在浏览器选替换媒体并点按“应用片段”。打开“图像扭曲”，将四个“角定位”控制柄逐一对齐。

4. 开启“防抖动”把预览锁定在表面上，渲染仍保留原有运动。关闭后可查看运动中的合成结果。
