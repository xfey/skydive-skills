---
name: fl-studio-loop-takes
title: "循环录音与分遍轨道"
description: "分遍录制对齐的片段，控制叠加回放，避免把前几遍重复录入。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["循环录音", "混合录音", "分遍录音"]
sources:
  - title: "Image-Line · Audio Recording"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/recording_audio.htm"
  - title: "Image-Line · The Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist.htm"
---

# 循环录音与分遍轨道

1. 在播放列表（**F5**）用【轨道模式 > 音频轨道】建立链接。在混音器（**F9**）选硬件输入、EXT 取音，开启磁盘录音预备。EXT 排除经该轨返回的旧录音。

2. 切到乐曲模式，在播放列表标尺按 **⌘**（**Ctrl**）拖出录音范围。启用主工具栏的【循环录音】。

3. 关闭【混合录音】使循环时先前录音静音，开启则叠加回放。混合控制听到的内容，取音位置决定写入文件的信号。

![循环范围 → 固定边界 · 各遍录音 → 起点对齐 · 组合 → 保留选中片段](./assets/diagram.svg)

4. 在录制选项选将音频录入播放列表，反复播放选区。停止后展开轨道组，查看各行起点对齐的分遍剪辑。

5. 用 **C** 跨分遍轨道切片，按 **T** 使每段仅保留一个可听剪辑。将选用片段放到同轨并重叠即可使用内置交叉淡化。
