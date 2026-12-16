---
name: logic-pro-groove-quantization
title: "音乐律动轨道与片段量化范围"
description: "提取其他演奏的时序，并根据音符到网格的距离限制校正范围。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["音乐律动轨道", "音乐律动模板", "Q-范围", "Q-琶音"]
sources:
  - title: "Apple · Logic Pro · 使用音乐律动轨道控制时序"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp9a69ce11/mac"
  - title: "Apple · Logic Pro · 创建音乐律动模板"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp3fe6a76e/mac"
  - title: "Apple · Logic Pro · 高级量化参数"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp35029a2b/mac"
---

# 音乐律动轨道与片段量化范围

音乐律动轨道向勾选的轨道提供时序，音乐律动模板则是可逐片段选用的具名网格。

1. 按住 Control 点按轨道头，在“配置轨道头”启用“音乐律动轨道”。点按参考轨道的星号位置，再勾选要跟随的轨道。

2. 要重复使用网格，选择源片段，在 `片段检查器 > 量化` 选“制作音乐律动模板”。将源片段保留在项目中。

3. 在目标 MIDI 片段的“量化”中选该模板，展开“更多”。“Q-力度”为 0% 保留原力度，100% 采用 MIDI 模板力度。

![±20 个嘀嗒时参与量化的音符](./assets/diagram.svg)

4. “Q-范围”为 +20 个嘀嗒时只校正偏离网格超过 20 个嘀嗒的音符。−20 只校正窗口内音符，0 则全部参与。

5. “Q-强度”控制移动距离的比例。“Q-琶音”错开同时起音的音符，正值由低到高，负值由高到低。
