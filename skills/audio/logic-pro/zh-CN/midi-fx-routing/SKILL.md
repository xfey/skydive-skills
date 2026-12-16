---
name: logic-pro-midi-fx-routing
title: "MIDI 效果顺序与处理结果录制"
description: "在选定插件后设置 MIDI 录制点，并将生成的音符送到另一软件乐器轨道。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["MIDI 效果", "在此将 MIDI 录制到轨道", "内部 MIDI 输入"]
sources:
  - title: "Apple · Logic Pro · 使用 MIDI 插件"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcef1c11e8f/mac"
  - title: "Apple · Logic Pro · 将 MIDI 通过内部发送到软件乐器轨道"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp1efa7c4d/mac"
---

# MIDI 效果顺序与处理结果录制

MIDI 效果在乐器发声前处理事件。录制点位置决定哪些变换会写入音符。

1. 按 **X**。在软件乐器通道条的乐器上方 MIDI 效果插槽中，依次插入 Chord Trigger 和 Arpeggiator。

2. 上方效果先生成和弦，下方效果将它拆成琶音。交换顺序后，琶音的每一步都会生成和弦。

3. 点按最后一个需要录入的效果右侧箭头，选择在此将 MIDI 录制到轨道。两个黄色三角形标明插件正下方的录制点。

![MIDI 录制点](./assets/diagram.svg)

4. 按 **R** 录制。三角形下方的效果保持实时处理，结果不写入片段。再次选同一命令可移除录制点。

5. 要录到其他轨道，在接收乐器轨道的 `轨道检查器 > 内部 MIDI 输入 > MIDI 到轨道` 选择来源，并启用接收轨道录音。
