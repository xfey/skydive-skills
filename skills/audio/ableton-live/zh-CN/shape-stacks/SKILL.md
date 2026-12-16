---
name: ableton-live-shape-stacks
title: "Shape 旋律轮廓与 Stacks 和弦排列"
description: "绘制音高轮廓，或逐个调整生成和弦的类型、转位和偏移。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["生成工具", "Shape", "Stacks"]
sources:
  - title: "Ableton · Live 12 · MIDI 工具"
    url: "https://www.ableton.com/zh-cn/live-manual/12/midi-tools/"
---

# Shape 旋律轮廓与 Stacks 和弦排列

在 MIDI Clip 打开 `Generate`。框选时间可限定生成范围，否则将填满循环。重叠素材可能被替换。

1. 在 `Shape` 中绘制轮廓或选择预设，用 `Pitch` 限定音区。在图中按住 **⌥**（**Alt**）拖动选择时间。

2. `Rate` 设置最短音长，`Tie` 按几率连接音符，`Density` 控制疏密。`Jitter` 在指定范围内随机改变音高。

3. 在 `Stacks` 选中一个和弦图示。上下拖动或按 **⌘↑/↓**（**Ctrl+↑/↓**）更换和弦类型。悬停可在状态栏查看和弦。

![轮廓与声部排列](./assets/diagram.svg)

4. 用 `Inversion` 调整转位。`Duration` 和 `Offset` 以原和弦时长的八分之一为单位调整。

5. 参数随当前选中的和弦切换。关闭 `Auto` 后按 **⌘Enter**（**Ctrl+Enter**）写入和弦进行。
