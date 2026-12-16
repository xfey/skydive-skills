---
name: logic-pro-midi-transform
title: "MIDI 变换的筛选条件与预置操作"
description: "将音符事件人性化、限制力度，或同步缩放位置与长度实现半速或倍速。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["MIDI 变换", "人性化", "力度限制", "倍速"]
sources:
  - title: "Apple · Logic Pro · 使用 MIDI 变换设置"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp215821c0/mac"
  - title: "Apple · Logic Pro · MIDI 变换窗口预置"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp215831be/mac"
---

# MIDI 变换的筛选条件与预置操作

变换会改写事件。重复应用速度或随机化预置时，结果会累积。

1. 选中 MIDI 事件按 **⌘9**（`窗口 > 打开 MIDI 变换`），也可在钢琴卷帘的 `功能 > MIDI 变换` 选预置。

2. 上方条件筛选事件，例如“状态 = 音符”。“仅选择”预选匹配项，“选择并操作”处理匹配项，“仅操作”忽略条件并处理当前所选内容。

3. “人性化”分别随机改变位置、力度和长度。只需改变力度和时长时，将位置变化量设为零。

![同时缩放位置与长度](./assets/diagram.svg)

4. “固定力度”为所选音符设置相同力度。“力度限制器”只限制上限，保留较弱的音符。

5. “倍速”将位置和长度都除以 2，“半速”则都乘以 2。若事件超出片段末尾，向右扩展片段边界。
