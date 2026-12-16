---
name: ableton-live-export-format
title: "PCM 导出、标准化与抖动"
description: "选择交付精度，避免多次抖动，控制分析文件与 MP3 输出。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["PCM", "抖动", "标准化", "位深"]
sources:
  - title: "Ableton · Live 12 · 管理文件和 Set"
    url: "https://www.ableton.com/zh-cn/live-manual/12/managing-files-and-sets/#exporting-audio-and-video"
  - title: "Ableton · Live 12 · Live 键盘快捷键"
    url: "https://www.ableton.com/zh-cn/live-manual/12/live-keyboard-shortcuts/"
---

# PCM 导出、标准化与抖动

选择【文件 > 导出音频/视频】或按 **⇧⌘R**（**Ctrl+Shift+R**）。采样率决定时间分辨率，PCM 位深决定振幅精度。

1. 设置【采样率】，开启【PCM 编码】。在【文件类型】选择 WAV、AIFF 或 FLAC 及其支持的位深。还需后期处理时选 **32 位 WAV**，不加抖动。

2. 【标准化】将最高峰值调至满刻度。它无法统一听感响度，还可能改变文件间的电平关系。

3. 最终降至 **24 或 16 位**时只加一次抖动。默认三角模式。矩形模式的噪声较少，但量化误差较大。

![峰值与位深处理](./assets/diagram.svg)

4. `POW-r` 1、2、3 将噪声向高频整形，仅用于最终交付，之后避免再次降低位深或进行母带处理。

5. 【创建分析文件】额外生成 `.asd` 供 Live 再次载入。还可同时输出一份 **320 kbps** 的 MP3。
