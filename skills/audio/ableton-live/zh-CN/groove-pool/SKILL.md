---
name: ableton-live-groove-pool
title: "律动池参数与应用律动"
description: "平衡直拍量化、时序偏移与力度，再把律动写入 Clip。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["律动池", "律动", "应用律动"]
sources:
  - title: "Ableton · Live 12 · 使用律动"
    url: "https://www.ableton.com/zh-cn/live-manual/12/using-grooves/"
---

# 律动池参数与应用律动

从浏览器拖动 `.agr` 到 MIDI Clip 或已 Warp 的音频 Clip。引用同一律动的 Clip 共享律动池设置。

1. 按 **⌥⌘6**（**Ctrl+Alt+6**）打开律动池。用【基准】指定测量律动偏移的节拍单位。

2. 【量化】先校正原有时序，**100%** 吸附到基准网格。再用【律动】控制向律动位置移动的幅度。

3. 【随机】独立偏移各音符，同一和弦内也可错开。【力度】范围为 **−100 到 +100**，负值反转重音。

![律动处理顺序](./assets/diagram.svg)

4. 【整体强度】统一缩放律动、随机与力度，最高 **130%**。前置量化单独生效。

5. 点击 Clip 律动选择器上方的【应用律动】，移动 MIDI 音符或创建音频 Warp 标记。律动选择器随后回到【无】。
