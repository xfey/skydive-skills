---
name: reaper-performance-meter
title: "性能表、缓冲与预处理"
description: "对照实时音频块时限、各轨处理负载和插件延迟补偿。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["性能表", "实时负载", "延迟补偿", "缓冲"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 45"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=45"
  - title: "REAPER Videos · Adjusting the Buffer or Block Size"
    url: "https://www.reaper.fm/videos.php#303eDz-8SW0"
---

# 性能表、缓冲与预处理

1. 用 `View > Performance Meter` **⌥⌘P**（**Ctrl+Alt+P**）打开性能表。右键勾选 `Display realtime (RT) CPU` 和 `Display RT longest-block processing time`。

2. 48 kHz 下，128 个采样的时长为 128 ÷ 48000 × 1000 ≈ 2.67 毫秒。即使平均负载低，单个实时音频块也可能超时。

3. 显示各轨效果负载并按 CPU 排序。循环同一区间，旁通待查效果链。`PDC` 以采样数显示延迟补偿，和运算负载分开看。

![48 kHz 下的单块时长](./assets/diagram.svg)

4. 在 `Preferences > Audio > Device` 或驱动面板调块大小。更大的块能留出更多处理时间，也会增加实时监听延迟。

5. 在 `Preferences > Audio > Buffering` 启用 `Anticipative FX processing`。`Render-ahead` 以毫秒设定可预处理轨道的提前量。实时输入仍需即时处理。

6. 右键点轨道面板，选 `Track performance options > Prevent anticipative FX`，可单独排除对时序敏感的效果链。对照实时负载再决定其他轨的设置。
