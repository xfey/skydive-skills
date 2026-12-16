---
name: final-cut-pro-stabilization
title: "防抖动方法与果冻效应校正"
description: "区分意外抖动、主动运镜与传感器歪斜。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["惯性相机", "平滑相机", "果冻效应"]
sources:
  - title: "Apple · 校正摇动视频"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verbacf92b/mac"
  - title: "Apple · 管理渲染文件"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver68a8c250/mac"
---

# 防抖动方法与果冻效应校正

防抖动会平移和缩放画面，补偿越强通常损失的边缘越多。

1. 按 **⌘B** 分离连续镜头。在视频检查器（**⌘4**）勾选“防抖动”。“自动”在分析后选择方法。

2. 平移和变焦镜头可选“惯性相机”，逐步提高“平滑”。若分析后出现“三脚架模式”，可用于固定机位画面。

![运动补偿与裁边，相机轨迹、平滑轨迹、可用画幅](./assets/diagram.svg)

3. “平滑相机”可分别调节平移、旋转和缩放的平滑量。主动变焦出现呼吸感时降低平滑缩放。

4. 运动中竖线倾斜或画面摆动时启用“果冻效应”。分别开关两项校正对比边缘，按 **⌃R** 渲染。
