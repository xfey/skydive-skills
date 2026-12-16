---
name: ableton-live-group-tracks
title: "嵌套编组与子混音路由"
description: "建立编组总线，保留自定义输出，区分轨道所属层级与实际音频路径。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["编组轨道", "子混音", "Audio To"]
sources:
  - title: "Ableton · Live 12 · 混音"
    url: "https://www.ableton.com/zh-cn/live-manual/12/mixing/#group-tracks"
  - title: "Ableton · Live 12 · Live 键盘快捷键"
    url: "https://www.ableton.com/zh-cn/live-manual/12/live-keyboard-shortcuts/"
---

# 嵌套编组与子混音路由

编组轨道可作为子混音总线，也可只用于整理轨道。只有实际路由到编组的信号才经过组内装置。

1. 选择多个轨道标题栏并按 **⌘G**（**Ctrl+G**），或选择【编辑 > 编组】。

2. 原先输出到总轨道的成员会改送编组。已有自定义输出可保持原路由。在各成员的 `Audio To` 查看去向。

3. 把已有编组与其他轨道再次编组即可嵌套。将内层编组送入外层编组，形成两级处理。

![编组关系与信号流](./assets/diagram.svg)

4. 选中编组按 **U** 折叠或展开成员。独奏按钮部分着色表示成员或内层编组正在独奏。

5. 按 **⇧⌘G**（**Ctrl+Shift+G**）取消编组。若要保留共用处理，先将这些装置移到另一条总线。
