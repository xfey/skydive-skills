---
name: logic-pro-chord-id
title: "Chord ID 和弦识别与全局和弦组"
description: "分析音频或 MIDI 中的和声，选择何时将结果应用到和弦轨道。"
app: logic-pro
app_name: "Logic Pro"
app_version: "12–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["Chord ID", "分析和弦", "和弦组"]
sources:
  - title: "Apple · Logic Pro · 在 Mac 版 Logic Pro 中分析音频或 MIDI 片段中的和弦"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp4993e80c/mac"
  - title: "Apple · Logic Pro · 编辑和弦"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp5bdc8ead/mac"
  - title: "Apple · Logic Pro · Logic Pro 12 新功能"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp022a8b80/mac"
---

# Chord ID 和弦识别与全局和弦组

Logic Pro 12 引入了 Chord ID。分析出的和弦可先附在片段上，之后再应用到共用和弦轨道。

1. 在轨道区域选择音频或 MIDI 片段。按住 Control 点按片段，选择 `和弦 > 分析和弦`，使结果保留在该片段中。

2. 要共用这些变化，从片段快捷键菜单选 `和弦 > 将片段和弦应用到和弦轨道`。事件会放在片段所在的时间位置。

3. 要直接分析，选择 `轨道 > 全局轨道 > 显示和弦轨道`，将片段拖到该轨道。每个片段生成独立的和弦组。

![片段的两种分析方式](./assets/diagram.svg)

4. 在 12.3 及以后版本中，若已开启循环，拖到和弦轨道时只添加循环范围内的和弦。要转移整个片段，先按 **C** 关闭已开启的循环。

5. 按住 Control 点按识别出的和弦，选“编辑和弦”更正根音、性质或低音。设为跟随全局和弦轨道的伴奏乐手会使用修正后的和弦。
