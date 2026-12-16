---
name: ableton-live-linked-editing
title: "多麦克风录音的链接轨道编辑"
description: "同步剪切、选择 Take 和调整淡化，保留各路音频的独立输出。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["链接轨道", "Comping", "相位"]
sources:
  - title: "Ableton · Live 12 · Arrangement 界面"
    url: "https://www.ableton.com/zh-cn/live-manual/12/arrangement-view/#linked-track-editing"
  - title: "Ableton · Live 12 · Comping"
    url: "https://www.ableton.com/zh-cn/live-manual/12/comping/"
---

# 多麦克风录音的链接轨道编辑

在拼接前链接同步录制的轨道，以保留麦克风间的时间差。链接会保留已有偏移，不能修复先前的错位。

1. 在 Arrangement 中多选轨道标题栏，右键选择【链接轨道】。链条图标标出链接关系。

2. 在一轨上选择时间，按 **⌘E**（**Ctrl+E**）分割或移动选区。其余链接轨道会沿用同一边界。

3. 按 **⌥⌘U**（**Ctrl+Alt+U**）显示 Take 轨。确认各麦克风的 Take 顺序一致，再按 **Enter** 复制选段。

![共享编辑边界](./assets/diagram.svg)

4. 让链接 Clip 的淡化边界保持一致。单独移动一路麦克风的切点会改变相位关系。

5. 要独立编辑时，在选中轨道标题栏右键选择【取消链接轨道】。链接本身不会创建编组总线。
