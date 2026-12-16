---
name: fl-studio-step-loops
title: "通道循环与摇摆混合"
description: "在同一样式内循环不同长度的序列，固化重复步进并逐通道调整摇摆。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["高级循环", "摇摆混合", "写入样式"]
sources:
  - title: "Image-Line · Channel Rack & Step Sequencer"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/channelrack.htm"
  - title: "Image-Line · Miscellaneous channel settings"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/chansettings_misc.htm"
---

# 通道循环与摇摆混合

1. 在通道机架（**F6**）左上方右键点击循环控件。【循环步进通道】从下一步边界开始重复步进行。

2. 【循环所有通道】也包含钢琴卷帘乐谱，按拍对齐。较短的行会在最长序列的范围内重复。

3. 启用【高级循环】，右键点击行尾循环控件，为各行设置循环点。三步和四步的循环每十二步重新对齐。

![四步 → 四次循环 · 三步 → 重音错位 · 摇摆 → 反拍延后](./assets/diagram.svg)

4. 在该行选择【写入样式】，将暗显的重复部分转成可编辑事件，之后每次重复都可独立修改。

5. 调高机架的【摇摆】旋钮，每隔一个十六分音符延后一次起音，延后步进与下一正拍之间的距离缩短。

6. 选中多行，打开【通道机架菜单 > 为选中通道设置摇摆混合】。0% 保持原时值，100% 完全采用机架的摇摆量。
