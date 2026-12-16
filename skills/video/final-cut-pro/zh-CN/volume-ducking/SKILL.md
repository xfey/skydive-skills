---
name: final-cut-pro-volume-ducking
title: "范围压低与音量关键帧"
description: "用四个可编辑关键帧在指定区间压低音乐。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["范围选择", "闪避", "音量"]
sources:
  - title: "Apple · 调整音量"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verc1fabb77/mac"
  - title: "Apple · 关键帧音频效果"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver717f5914/mac"
  - title: "Apple · 查看和更改音量"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verc1faad4f/mac"
---

# 范围压低与音量关键帧

外侧两点保持原电平，内侧两点决定压低后的平台。

1. 按 **R** 在音乐波形上拖选区间，下拉水平音量线。Final Cut Pro 自动在边界添加关键帧。

2. 例如先衰减 8 dB，用 **⌃L** 相对调整 −8。**⌃⌥L** 输入绝对值，会覆盖各自不同的初始电平。

![四点增益包络，下降、−8 dB、恢复](./assets/diagram.svg)

3. 按 **A**。首个外点前移会延长下降时间，末点后移会放慢恢复。按住 **⌥** 点按音量线可加点。

4. 按 **⌃A** 显示音频动画，**⇧⌘8** 显示音频指示器。同时调整内侧两点可改变压低量，保留过渡时间。
