---
name: ableton-live-note-probability
title: "力度偏移与音符几率编组"
description: "指定单音力度变化范围，让一组音符同时播放或随机选一。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["力度偏移", "几率", "Play One"]
sources:
  - title: "Ableton · Live 12 · 编辑 MIDI"
    url: "https://www.ableton.com/zh-cn/live-manual/12/editing-midi/"
---

# 力度偏移与音符几率编组

力度决定已触发音符的演奏强度，几率决定每轮播放时是否触发。

1. 打开钢琴卷帘下方的力度编辑器。上下拖动力度标记，或选中音符后输入数值并按 **Enter**。

2. 调节力度偏移，或按住 **⌘**（**Ctrl**）从力度标记上下拖动。基础力度 **60**、偏移 **+20** 时，每次播放从 **60–80** 随机取值。

3. 负偏移将范围向下扩展。双击带范围的力度标记可将偏移归零。

![力度与触发几率](./assets/diagram.svg)

4. 从 Clip 内容工具栏下拉菜单打开 `Chance`，拖动几率标记，范围为 **0%–100%**。

5. 多选音符。`Play All` 让整组同响或同停（菱形），`Play One` 在触发时随机选一个音符（三角形）。右键单击编组标记可切换类型。
