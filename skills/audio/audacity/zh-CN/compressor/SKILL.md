---
name: audacity-compressor
title: "压缩器曲线、时间参数与传统模式"
description: "设定新版压缩器的输入输出曲线和瞬态响应，或复现传统峰值压缩方式。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["压缩器", "比率", "超前(毫秒)", "传统压缩器"]
sources:
  - title: "Audacity Manual · Compressor"
    url: "https://manual.audacityteam.org/man/compressor.html"
  - title: "Audacity Manual · Legacy Compressor"
    url: "https://manual.audacityteam.org/man/legacy_compressor.html"
  - title: "Audacity Manual · Effect Menu"
    url: "https://manual.audacityteam.org/man/effect_menu.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 压缩器曲线、时间参数与传统模式

Audacity 3.6 引入可变拐点宽度、前瞻和独立增益补偿。传统压缩器的参数无法逐项照搬。

1. 打开 `效果器 > 音量与压缩 > 压缩器`。用 `阙值 (dB)` 设起压电平，`比率` 设阈值以上的斜率。

2. 硬拐点、阈值 −18 dB、压缩比 4:1 时，稳定的 −6 dB 输入高出阈值 12 dB。压缩后只高出 3 dB，补偿前输出为 −15 dB。

3. 增大 `拐点宽度 (dB)` 使压缩平滑介入。缩短 `攻击(毫秒)` 可加快压缩，增大 `超前(毫秒)` 可提前响应起音。

![超过阈值的输入 −6 dB，比率 · 4:1 −15 dB，补偿增益 (dB) 示例 +3 → −12 dB](./assets/diagram.svg)

4. `释放(毫秒)` 控制恢复速度。字间音量反复起伏时延长释放。`补偿增益 (dB)` 在压缩后统一增加增益。

5. 要用 3.6 之前的算法，选 `效果器 > 传统 > 传统压缩器`。其 `噪声基底`、`基于峰值压缩` 与可选的 0 dB 补偿沿用旧模型。
