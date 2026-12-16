---
name: audacity-noise-reduction
title: "降噪特征采集与残留试听"
description: "采集稳定底噪，调整衰减量，试听将被移除的声音。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["降噪", "取得噪声特征", "保留噪音"]
sources:
  - title: "Audacity Manual · Noise Reduction"
    url: "https://manual.audacityteam.org/man/noise_reduction.html"
  - title: "Audacity Manual · Effect Menu"
    url: "https://manual.audacityteam.org/man/effect_menu.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 降噪特征采集与残留试听

第一遍学习噪声频谱。第二遍处理新选区，与噪声频率重叠的有效声音也可能受影响。

1. 只选噪声，至少 2048 个采样点，最好取有代表性的几秒。打开 `效果器 > 噪音移除与修复 > 降噪`。

2. 点 `取得噪声特征`，窗口会关闭。两步的采样率须一致。重新选择要处理的含噪区域，再打开同一效果。

3. `降噪强度 (dB)` 可从 6 dB 左右起调。提高 `灵敏度` 会将更多信号判为噪声。

![取得噪声特征 只取噪声，保留噪音 将移除的声音，去除 保留的声音](./assets/diagram.svg)

4. 选 `保留噪音` 并点 `预览`，听将被丢弃的部分。若能辨认出音符或辅音，降低灵敏度或衰减量。

5. 若有零散音调伪影，将 `频率平滑（频带）` 调高几个频带。点 `应用` 前切回 `去除`，否则会留下被移除的声音。
