---
name: logic-pro-piano-roll-quantize
title: "钢琴卷帘的时间量化与音阶量化"
description: "按比例校正所选音符起点，并将音高限制到指定根音与音阶。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["钢琴卷帘", "时间量化", "音阶量化", "摇摆"]
sources:
  - title: "Apple · Logic Pro · 量化音符的时序"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpfa6e7f80/mac"
  - title: "Apple · Logic Pro · 量化音符的音高"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpf4f544d2/mac"
---

# 钢琴卷帘的时间量化与音阶量化

时间量化水平移动音符，音阶量化改变音高。两者都可只作用于所选音符。

1. 选择 MIDI 片段，按 **P**，在钢琴卷帘中选音符。在左侧检查器中选“时间量化”。按 **Q** 应用当前网格。选“关”可恢复原始时序。

2. 按需要保留的最短节奏单位选时值。每拍三等分时选三连音网格，使中间起音保持在直拍网格线之间。

3. “强度”为 100% 时起音完全对齐目标。设为 50% 时，晚 20 个嘀嗒的音符仍晚 10 个嘀嗒。

![将偏晚的起音移向网格](./assets/diagram.svg)

4. “摇摆”为 50% 时每对细分均匀。增大数值可推迟每对的第二个细分，第一个仍在拍点。

5. 要校正音高，只选需要归入调内的音符，在“音阶量化”下设置调与音阶。保留的半音经过音不要选中。
