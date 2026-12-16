---
name: audacity-lufs-delivery
title: "节目响度与限峰交付"
description: "按交付要求调整混音的整体 LUFS 响度，并处理增益带来的峰值变化。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["LUFS", "响度标准化", "限幅器", "EBU R128"]
sources:
  - title: "Audacity Manual · Mixing Audio Tracks"
    url: "https://manual.audacityteam.org/man/mixing.html"
  - title: "Audacity Manual · Loudness Normalization"
    url: "https://manual.audacityteam.org/man/loudness_normalization.html"
  - title: "Audacity Manual · Limiter"
    url: "https://manual.audacityteam.org/man/limiter.html"
  - title: "Audacity Manual · Perceived Loudness (EBU R 128)"
    url: "https://manual.audacityteam.org/man/perceived_loudness_ebu_r_128.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 节目响度与限峰交付

按最终声道布局设定目标。逐轨调整响度无法预知叠加后的节目响度。

1. 选 `轨道 > 混音 > 混音并渲染到新轨道` 后将原轨静音。仅选完整混音，包括预定的淡入淡出。避免重复施加主效果。

2. 在 `效果器 > 音量与压缩 > 响度标准化` 选 `感知响度`。按交付要求输入，如 EBU R128 的 −23 LUFS 或立体声播客示例目标 −16 LUFS。

3. 从 −20 到 −16 LUFS 约需提升 4 dB。−2 dBFS 峰值可能升至 +2 dBFS。中间混音保留 32 位浮点。

![源混音 −20 LUFS，响度增益 +4 dB，峰值限制 上限 −1 dBFS](./assets/diagram.svg)

4. 在同组打开 `限幅器`。以 −1 dBFS 采样峰值上限为例，将 `阙值 (dB)` 和 `补偿目标(dB)` 都设为 −1，避免额外补偿。

5. 限幅会改变整体响度。用 LUFS 表测量最终输出，必要时回调前级增益。若有 dBTP 要求，编码后还要用真峰值表测量。
