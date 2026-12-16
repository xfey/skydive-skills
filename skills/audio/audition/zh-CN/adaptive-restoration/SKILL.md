---
name: audition-adaptive-restoration
title: "自适应降噪、降噪与减少混响"
description: "针对变化的底噪、宽频噪声或过长的房间尾音选择实时修复效果。"
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["自适应降噪", "DeNoise", "减少混响"]
sources:
  - title: "应用降噪技术和恢复效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/effects-reference/noise-reduction-restoration-effects.html"
  - title: "在处理多轨会话时应用效果 | Audition"
    url: "https://helpx.adobe.com/cn/audition/desktop/applying-effects/applying-effects-multitrack-editor.html"
---

# 自适应降噪、降噪与减少混响

持续变化的底噪与每次起音后的反射尾音需要分别处理。

1. 在`窗口 > 效果组`中，单段录音选**剪辑效果**，同一空间的多段录音选**轨道效果**。从**降噪/恢复**插入效果。

2. 使用**自适应降噪**时从纯背景段开始播放，前几秒用于估算底噪。用**降噪幅度**设衰减深度，用**噪声量**估计噪声占比。

![自适应降噪 · 跟踪变化的底噪 · 降噪 · 宽频底噪 · 减少混响 · 缩短反射尾音](./assets/diagram.svg)

3. 用**微调噪声基准**修正估计值。短促干扰可减小 **FFT 大小**。相邻频带变薄时提高**宽频保留**。

4. 实时**降噪**（DeNoise）无需采样。根据噪声分布选**聚焦处理**频段，从零逐步增加处理量。

5. 使用**减少混响**时循环播放句尾，按尾音调整处理量（0%–100%）。用**自动增益**或输出增益补偿电平，再旁路比较。
