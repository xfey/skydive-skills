---
name: ableton-live-clip-launch
title: "Clip 触发模式、量化与 Legato"
description: "设置按下和松开的行为、重复触发间隔以及切换 Clip 时的播放位置。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["触发模式", "Legato", "触发量化"]
sources:
  - title: "Ableton · Live 12 · 触发 Clip"
    url: "https://www.ableton.com/zh-cn/live-manual/12/launching-clips/"
  - title: "Ableton · Live 12 · Live 键盘快捷键"
    url: "https://www.ableton.com/zh-cn/live-manual/12/live-keyboard-shortcuts/"
---

# Clip 触发模式、量化与 Legato

双击 Session Clip，打开带触发图标的 Clip 面板。先多选 Clip 可统一编辑触发设置。

1. `Trigger` 按下即触发，松开无动作。`Gate` 按下开始，松开停止。

2. `Toggle` 每次按下交替启动和停止。`Repeat` 按住时按 Clip 量化间隔反复触发。

3. `None` 立即触发，指定节拍单位使用本 Clip 的网格，`Global` 跟随控制栏的全局量化设置。

![按住触发键与播放位置](./assets/diagram.svg)

4. 按 **⌘6/7/8/9/0**（**Ctrl+6/7/8/9/0**）依次对应十六分、八分、四分、一小节和关闭全局触发量化。

5. 为将要触发的 Clip 开启 `Legato`，即可接续同轨上一 Clip 的拍点，即使关闭触发量化也能延续播放位置。
