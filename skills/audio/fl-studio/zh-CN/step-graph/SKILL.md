---
name: fl-studio-step-graph
title: "步进音序器与图形编辑器"
description: "设置步进触发位置，逐步编辑音符属性和起音偏移。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["步进音序器", "图形编辑器", "偏移"]
sources:
  - title: "Image-Line · Channel Rack & Step Sequencer"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/channelrack.htm"
  - title: "Image-Line · Keyboard & Mouse Shortcuts"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/basics_shortcuts.htm"
---

# 步进音序器与图形编辑器

1. 按 **F6** 打开通道机架并选择样式。左键点击或横拖步进音序器的格子来启用步进，右键拖动清除。

2. 右键点击通道按钮，选【每 2 步填充】、4 步或 8 步。用【高级填充】把指定次数的触发分布在一个周期内。

3. 选中该行并打开【图形编辑器】（**⌘K**，**Ctrl+K**）。横拖柱条连续写入数值。力度控制起音强弱，声像控制左右位置。

![每两步填充 → 均匀触发 · 力度 → 重音分布 · 偏移 → 延后两次触发](./assets/diagram.svg)

4. 【音符】按半音改音高，【微调音高】用于更小的偏移。逐音声像和微调音高需音源支持。

5. 调高【偏移】可延后起音，最大值略小于一个十六分音符。要在某格之前起音，可将前一格向后推。

6. 在【通道机架菜单 > 静音已移除的步进】中保留数值，以便重新启用步进时恢复原来的图形设置。
