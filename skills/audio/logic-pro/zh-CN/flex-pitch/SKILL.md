---
name: logic-pro-flex-pitch
title: "Flex 音高控制点与 MIDI 提取"
description: "调整音高漂移、微调、颤音、增益和共振峰，再提取可编辑的 MIDI 音符。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["Flex Pitch", "Flex 音高", "颤音", "共振峰偏移"]
sources:
  - title: "Apple · Logic Pro · 使用 Flex Pitch 编辑音高和时序"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpc53e6bef/mac"
  - title: "Apple · Logic Pro · 根据音频录音创建 MIDI"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpe2fd1b83/mac"
---

# Flex 音高控制点与 MIDI 提取

Flex Pitch 将单音录音显示为独立音符，音符内的曲线显示音高变化。

1. 选择音频片段，按 **E**，在音频轨道编辑器打开 Flex，从 Flex 模式菜单选 `Flex Pitch`。

2. 上下拖移音符按半音移调，左右拖移调整时序，拖动两端改变长度。误连的音符可用剪刀拆开。

3. 将指针移到音符上。上下拖动上方两角分别改变起音和尾音的音高漂移。下方左角调增益，右角调共振峰偏移。

![检测音符的六个控制点](./assets/diagram.svg)

4. “音高微调”按音分调整，“颤音”控制周期性波动的深度。Apple 当前手册将颤音列在上中点、微调列在下中点。若布局相反，以悬停标签为准。

5. 从编辑器选 `编辑 > 根据 Flex Pitch 数据创建 MIDI 轨道`。轨道上的每个音频片段都会生成一个 MIDI 片段，沿用校正后的音高和时长。
