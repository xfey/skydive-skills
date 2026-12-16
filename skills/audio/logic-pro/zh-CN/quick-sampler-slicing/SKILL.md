---
name: logic-pro-quick-sampler-slicing
title: "Quick Sampler 切片与 MIDI 重组"
description: "设置切片边界与键位，将原节奏拷贝为 MIDI 片段。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["Quick Sampler", "切片", "瞬变", "拷贝 MIDI 样式"]
sources:
  - title: "Apple · Logic Pro · 将音频添加到 Quick Sampler"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpc1e3525a/mac"
  - title: "Apple · Logic Pro · 切片模式"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp18515788/mac"
---

# Quick Sampler 切片与 MIDI 重组

Quick Sampler 将单个采样划分为由琴键触发的切片。切片标记同时决定起音和重建的节奏。

1. 在乐器插槽载入 Quick Sampler。将音频拖到 `Original` 保留调音与长度，或拖到 `Optimized` 自动分析。选 `Slice`。

2. 选 `Transient` 后提高灵敏度可增加标记。`Beat Divisions` 按拍值，`Equal Divisions` 按固定数量等分，`Manual` 手动切分。

3. 拖移黄色标记校正起音。点按标记底部的播放图标试听切片。蓝色标记限定整个可播放采样。

![从 C1 开始映射切片](./assets/diagram.svg)

4. 设 `Start Key`，选择半音、白键或黑键映射。`Gate` 让松键触发释音。`Play to End` 允许切片播放到采样结束标记。

5. 选 `操作 > 拷贝 MIDI 样式`，在播放头处粘贴到 Quick Sampler 轨道。重排音符即可改变切片触发顺序。
