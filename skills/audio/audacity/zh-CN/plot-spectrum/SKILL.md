---
name: audacity-plot-spectrum
title: "绘制频谱与 FFT 分辨率"
description: "读取单音峰值，选择 FFT 长度，比较不同选区的频谱。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["绘制频谱", "FFT", "频谱"]
sources:
  - title: "Audacity Manual · Plot Spectrum"
    url: "https://manual.audacityteam.org/man/plot_spectrum.html"
  - title: "Audacity Manual · Spectrogram View"
    url: "https://manual.audacityteam.org/man/spectrogram_view.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 绘制频谱与 FFT 分辨率

频谱对选区内各分析窗求平均。要定位音调出现的时间，可改看频谱图。

1. 选取稳定片段并打开 `分析 > 绘制频谱`。在 `算法` 选 `频谱` 查看电平随频率的分布。

2. `大小` 不应超过采样点数。FFT 频点间距 = 采样率 ÷ 点数。48 kHz 下 1024 点为 46.9 Hz，8192 点为 5.86 Hz。

3. 长窗便于区分相邻音调。短窗可在同一段内平均更多数据块，但可能合并相邻峰值。

![1024 点 · 48 kHz 间距 46.9 Hz，8192 点 · 48 kHz 间距 5.86 Hz，谐波序列 f · 2f · 3f · 4f](./assets/diagram.svg)

4. 从 `线性频率` 切至 `对数频率` 展开低频。指针移到尖峰附近，对照最近峰值与光标频率。

5. 改变波形选区后点 `重绘`。比较时保持窗函数与点数不变。`导出` 将频谱保存为文本。
