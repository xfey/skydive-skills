---
name: obs-studio-noise-suppression
title: "RNNoise 与 Speex 噪声抑制"
description: "选择人声降噪方式，调整 Speex 衰减量，并在电平检测前处理底噪。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["噪声抑制", "RNNoise", "Speex"]
sources:
  - title: "Noise Suppression Filter"
    url: "https://obsproject.com/zh-cn/kb/noise-suppression-filter"
  - title: "OBS Studio · obs-filters · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/obs-filters/data/locale/zh-CN.ini"
---

# RNNoise 与 Speex 噪声抑制

噪声抑制在讲话和停顿期间都能减轻背景噪声。单用噪声门时，一旦开门，背景声也会通过。

1. 在`混音器`打开麦克风菜单，选`滤镜`，点 + 添加`噪声抑制`。仅对独立麦克风处理，避免音乐进入语音降噪。

2. `方式`选`RNNoise（高质量，更多CPU使用率）`可针对语音处理。此模式没有 Speex 的电平滑块，持续的乐音也可能被改变。

3. 需要较低 CPU 开销时选`Speex （低CPU使用率，低质量）`。`抑制水平`范围为 −60 至 0 dB，越负抑制越强。稳定风扇声可从 −20 dB 附近开始。

![语音降噪前后的示意波形与 Speex 抑制滑块](./assets/diagram.svg)

4. 若轻辅音断续，向 0 调高数值。加大抑制无法修复输入端已削波的峰值。

5. 把降噪放在噪声门或扩展器上方。后级检测到的底噪会降低，应按处理后的静音段电平设阈值。
