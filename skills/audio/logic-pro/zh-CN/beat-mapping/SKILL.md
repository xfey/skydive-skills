---
name: logic-pro-beat-mapping
title: "根据 MIDI 音符和音频瞬变映射节拍"
description: "将标尺位置对应到自由演奏，生成速度事件并保留参考演奏的时序。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["节拍映射", "分析瞬变", "速度"]
sources:
  - title: "Apple · Logic Pro · 在 MIDI 片段上"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp46a73246/mac"
  - title: "Apple · Logic Pro · 在音频片段上"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp6338b8d1/mac"
  - title: "Apple · Logic Pro · 自动节拍映射"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp85d272f0/mac"
  - title: "Midifan · 将自由录制的 MIDI 对齐到小节与节拍"
    url: "https://www.midifan.com/modulearticle-detailview-7910.htm"
---

# 根据 MIDI 音符和音频瞬变映射节拍

节拍映射改变各拍在实际时间轴上的间距。稀疏的参考事件更便于辨认节拍。

1. 按 **G**，按住 Control 点按全局轨道头，启用“节拍映射”，同时显示“速度”轨道。

2. 选中 MIDI 片段。音符密集时，可把各小节强拍音符单独拷到临时 MIDI 轨道，选中该片段作为参考。

3. 音频可点按轨道标题，选 `节拍映射 > 分析瞬变`。用 **−/+** 减少或增加蓝色瞬变线。

![连接标尺拍位与起音](./assets/diagram.svg)

4. 点按上方标尺的拍位，将竖线底端拖至下方对应的起音处。按从左到右的顺序连接，Logic 会插入速度事件。

5. 参考事件规则时，从轨道标题打开“从片段获取节拍”。按参考节奏选择时值，例如每四分音符一个事件时选四分音符。
