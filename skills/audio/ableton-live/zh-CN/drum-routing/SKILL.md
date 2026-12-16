---
name: ableton-live-drum-routing
title: "鼓机架打击垫路由、阻断组和返送链"
description: "分配输入音符，设置互斥发声与内部返送，按需连同 MIDI 一起提取信号链。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["鼓机架", "阻断组", "返送链", "提取信号链"]
sources:
  - title: "Ableton · Live 12 · 乐器机架、鼓机架与效果器机架"
    url: "https://www.ableton.com/zh-cn/live-manual/12/instrument-drum-and-effect-racks/#drum-racks"
---

# 鼓机架打击垫路由、阻断组和返送链

一个打击垫代表一个输入音符及接收该音符的所有链。一个打击垫可以同时触发多条链。

1. 展开链列表和输入/输出面板。`Receive` 选择接收音符，`Play` 指定传给乐器的音符。

2. 将互斥发声的链设为同一 `Choke` 阻断组（**1–16**）。新触发会让组内其他链静音。`All Notes` 会禁用 Play 与 Choke。

3. 显示返送区域，拖入音频效果器。每个鼓机架最多支持 **6** 条内部返送链。

![鼓机架信号路径](./assets/diagram.svg)

4. 展开发送，调高对应链的发送量。发送从链推子后取信号，用 `Audio To` 设置返送输出目标。

5. 在 Session 混音器展开机架，把链拖到混音器空白处，提取装置和 MIDI。仅需装置时从机架链列表拖出。
