---
name: audacity-level-targets
title: "LUFS、RMS、峰值标准化与放大"
description: "按响度、平均能量、峰值目标或统一增益调整所选音频。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["响度标准化", "标准化", "增幅（放大）", "方均根", "LUFS"]
sources:
  - title: "Audacity Manual · Loudness Normalization"
    url: "https://manual.audacityteam.org/man/loudness_normalization.html"
  - title: "Audacity Manual · Normalize"
    url: "https://manual.audacityteam.org/man/normalize.html"
  - title: "Audacity Manual · Amplify"
    url: "https://manual.audacityteam.org/man/amplify.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# LUFS、RMS、峰值标准化与放大

`效果器 > 音量与压缩` 下这三种处理都调整增益。增益所依据的测量方式决定了最终对齐的指标。

1. 在 `响度标准化` 选 `感知响度` 设 LUFS 目标，或选 `方均根` 设未加权均方根电平。测整体响度应选全段。

2. `将单声道视为双声道 (推荐)` 按双声道重放计算单声道。关闭后单声道 LUFS 计算会相差约 3 dB。

3. `标准化` 通过 `标准化峰值振幅至` 分轨设定峰值。只勾 `移除 DC 偏移量(垂直居中于 0.0)` 可校正偏移波形的中心。

![响度标准化 LUFS / RMS，标准化 逐轨对齐峰值，增幅（放大） 统一增加 4 dB](./assets/diagram.svg)

4. 关闭 `分别标准化立体声的两个声道` 可保留左右平衡。需要左右各自达标时才启用。

5. `增幅（放大）` 给各轨施加相同增益。`增益 (dB)` 与 `新峰值振幅 (dB)` 联动。−7 dB 的峰值增加 4 dB 后为 −3 dB。
