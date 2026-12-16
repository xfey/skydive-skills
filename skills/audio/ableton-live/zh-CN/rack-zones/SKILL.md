---
name: ableton-live-rack-zones
title: "乐器机架与 MIDI 效果器机架的区域"
description: "叠加并行链，按音高、力度和链选择器划分区域，分别设置淡化边界。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["乐器机架", "MIDI 效果器机架", "链选择器"]
sources:
  - title: "Ableton · Live 12 · 乐器机架、鼓机架与效果器机架"
    url: "https://www.ableton.com/zh-cn/live-manual/12/instrument-drum-and-effect-racks/#zones"
  - title: "Ableton · Live 12 · Live 键盘快捷键"
    url: "https://www.ableton.com/zh-cn/live-manual/12/live-keyboard-shortcuts/"
---

# 乐器机架与 MIDI 效果器机架的区域

音符进入所有同时满足各区域条件的链。乐器机架输出音频，MIDI 效果器机架继续向乐器发送 MIDI。

1. 选中装置标题按 **⌘G**（**Ctrl+G**）。包含乐器时创建乐器机架，仅编组 MIDI 效果器时创建 MIDI 效果器机架。展开链列表。

2. 将装置拖到不同的行。在 `Key` 中拖动区域下半部两端划分键盘。重叠区域可同时触发多层。

3. 用 `Vel` 设置 **1–127** 的力度范围。拖动上部窄条边缘，让输入力度在键盘或力度区域边界渐变。

![音符能进入哪些链](./assets/diagram.svg)

4. 在 `Chain` 中将各区域排在 **0–127** 标尺上。移动标尺上的链选择器，或将其映射到宏控制。

5. 链选择区域淡化在乐器机架中改变音量，在 MIDI 效果器机架中改变力度。不设置淡化时，切换后原链的尾音可自然衰减。
