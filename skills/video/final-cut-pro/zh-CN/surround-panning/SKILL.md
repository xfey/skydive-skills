---
name: final-cut-pro-surround-panning
title: "立体声平衡与环绕声声相"
description: "定位混音中的声源，并以关键帧控制扬声器间的移动。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["声相模式", "5.1 环绕声", "关键帧"]
sources:
  - title: "Apple · 设定音频声相"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verc1fabcd8/mac"
  - title: "Apple · 配置音频通道"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/verc1fab5f6/mac"
  - title: "Apple · 关键帧音频效果"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver717f5914/mac"
---

# 立体声平衡与环绕声声相

通道配置描述录音方式，声相模式决定如何分配到输出扬声器。

1. 在“音频检查器 > 声相 > 模式”选“立体声左/右”。声相量从左侧 −100 经过中心 0 到右侧 +100。

2. 5.1 项目选环绕声预置。“基本环绕声”保留默认通道位置，“对白”把更多信号送至中置扬声器。

![输出定位，立体声、5.1 环绕声、中置](./assets/diagram.svg)

3. 展开环绕声声相器定位声源。使用“对白”时，声相量越接近 100，声音越集中在中置通道。

4. 点按声相参数的菱形，移动播放头并设置第二个位置。按 **⌃A** 调整关键帧时序，按 **⇧⌘8** 查看各通道电平。
