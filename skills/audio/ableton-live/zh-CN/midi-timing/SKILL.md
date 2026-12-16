---
name: ableton-live-midi-timing
title: "Quantize、Span 与 MIDI 时间拉伸"
description: "将起音移向网格，调整音长，用速度曲线改变选区内部的疏密。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["变形工具", "量化", "Span", "Time Warp"]
sources:
  - title: "Ableton · Live 12 · MIDI 工具"
    url: "https://www.ableton.com/zh-cn/live-manual/12/midi-tools/"
  - title: "Ableton · Live 12 · Live 键盘快捷键"
    url: "https://www.ableton.com/zh-cn/live-manual/12/live-keyboard-shortcuts/"
---

# Quantize、Span 与 MIDI 时间拉伸

在 MIDI Clip 中选取时间或音符，打开 `Transform`。未选取时变形作用于循环区域。

1. 按 **⇧⌘U**（**Ctrl+Shift+U**）打开【编辑 > 量化设置…】。选择网格单位，量化开头、结尾或两者。量化结尾会改变音长。

2. `Amount` 为 **50%** 时，目标边界只向网格线移动一半距离。按 **⌘U**（**Ctrl+U**）复用量化设置。

3. 选择 `Span`。`Legato` 延伸至下一起音，`Tenuto` 以原音长为起点，`Staccato` 产生短促奏法。用 `Offset` 和 `Variation` 微调。

![同一选区的起音分布](./assets/diagram.svg)

4. 在 `Time Warp` 中拖动折点或设置 `Time` 和 `Speed`。`Range` 保持原时间范围，`Note End` 让结尾也参与拉伸。

5. 开启 Time Warp 内的 `Quantize` 让结果吸附网格。关闭 `Auto` 后按 **⌘Enter**（**Ctrl+Enter**）应用。
