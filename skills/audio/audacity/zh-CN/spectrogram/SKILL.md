---
name: audacity-spectrogram
title: "频谱图的分辨率、比例与对比度"
description: "在时间细节与频率分辨率间取舍，突出较弱的频率成分。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["频谱图设置", "窗口大小", "重新分配", "音高 (EAC)"]
sources:
  - title: "Audacity Manual · Spectrogram View"
    url: "https://manual.audacityteam.org/man/spectrogram_view.html"
  - title: "Audacity Manual · Spectrogram Settings"
    url: "https://manual.audacityteam.org/man/spectrogram_settings.html"
  - title: "Audacity Manual · Spectral Selection and Editing"
    url: "https://manual.audacityteam.org/man/spectral_selection.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 频谱图的分辨率、比例与对比度

横轴表示时间，纵轴表示频率，颜色表示强度。调整显示不会改变采样电平。

1. 从轨道三点菜单选 `频谱图`，再打开 `频谱图设置`。`比例` 用 `对数` 展开低频，用 `线性` 等距显示赫兹。

2. `算法` 中，`频率` 显示能量频带，`重新分配` 锐化谱线，`音高 (EAC)` 突出基频。

3. 区分邻近音调可增大 `窗口大小`。48 kHz 下 4096 点覆盖约 85 ms，未补零时 FFT 频点间距约 11.7 Hz。

![短窗 512 · 10.7 ms，长窗 4096 · 85.3 ms，局部时频区域 时间 × 频率](./assets/diagram.svg)

4. 定位瞬态可缩至 512 点，每窗约 11 ms。收窄显示频率上下限以突出目标区域。

5. 提高 `增益 (dB)` 可让弱成分更亮。增大 `范围 (dB)` 会显示更宽的电平区间。勾选 `启用频谱选区` 后可编辑频带。
