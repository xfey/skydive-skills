---
name: reaper-cc-velocity
title: "力度条与连续控制器曲线"
description: "分别编辑起音力度、表情、延音和弯音消息。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["力度", "控制器分道", "弯音", "贝塞尔"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 249"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=249"
  - title: "REAPER Videos · Editing MIDI Drum Velocity"
    url: "https://www.reaper.fm/videos.php#gEGpYf5gUNY"
---

# 力度条与连续控制器曲线

1. 双击 MIDI 对象，在钢琴卷帘下方左侧分道选择器里选 `Velocity`。向上拖分隔线可精细调节。

2. 上下拖力度条，把对应音符的起音力度调到 1 至 127。同时起音的音符可先选中一部分再调整。

3. 用分道加号显示另一种控制器，如 CC11 表情。控制器事件有独立的时间和通道，无需对齐音符起点。

![控制器曲线](./assets/diagram.svg)

4. 双击 CC 分道插点。在已有曲线上 **⇧ 点按**（**Shift 点按**）加点，**⌥ 点按**（**Alt 点按**）节点删除。

5. 右键点所选 CC 节点设置线段形状。CC64 延音通常用阶梯形，64–127 表示按下。渐变可选线性或贝塞尔。

6. 选择 `Pitch` 编辑弯音，结束后将曲线拉回中线。弯音对应的半音范围由接收乐器决定。
