---
name: ableton-live-piano-roll
title: "钢琴卷帘网格与音阶感知编辑"
description: "调整网格精度，限制显示的音高，把选中音符移入 Clip 音阶。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["钢琴卷帘", "折叠到音阶", "Fit to Scale"]
sources:
  - title: "Ableton · Live 12 · 编辑 MIDI"
    url: "https://www.ableton.com/zh-cn/live-manual/12/editing-midi/#folding-and-scales"
  - title: "Ableton · Live 12 · Live 键盘快捷键"
    url: "https://www.ableton.com/zh-cn/live-manual/12/live-keyboard-shortcuts/"
---

# 钢琴卷帘网格与音阶感知编辑

打开 MIDI Clip 的 MIDI 音符编辑器。网格控制时间，音阶设置影响音高行与支持音阶感知的工具。

1. 按 **⌘1/2**（**Ctrl+1/2**）缩窄或加宽网格。**⌘3**（**Ctrl+3**）切换三连音，**⌘4**（**Ctrl+4**）切换网格吸附。

2. 按 **⌘5**（**Ctrl+5**）切换固定网格与自适应缩放网格。拖动时按住 **⌘**（**Alt**）临时绕过吸附。

3. 在 Clip 视窗打开音阶模式，设置根音与音阶类型。在编辑器中按 **K** 高亮音阶，已有音符的音高不变。

![时间网格与音高调整](./assets/diagram.svg)

4. 按 **G** 启用【折叠到音阶】。此操作只限制显示，已有音符占用的音阶外音高行仍会保留。

5. 选中音符，在音高和时间工具面板点击 `Fit to Scale`，移到最近的音级。上下距离相同时优先向下。未启用音阶时此按钮不可用。
