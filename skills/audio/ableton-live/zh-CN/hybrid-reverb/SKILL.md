---
name: ableton-live-hybrid-reverb
title: "Hybrid Reverb 双引擎路由"
description: "串联或并联卷积与算法混响，区分引擎比例和干湿比例。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["Hybrid Reverb", "卷积混响", "算法混响"]
sources:
  - title: "Ableton · Live 12 · Live 音频效果器参考"
    url: "https://www.ableton.com/zh-cn/live-manual/12/live-audio-effect-reference/#hybrid-reverb"
---

# Hybrid Reverb 双引擎路由

Hybrid Reverb 结合脉冲响应（IR）与合成混响尾音。路由选择决定算法引擎接收的信号。

1. 从音频效果器加载装置。用 `Predelay` 设置原声与混响之间的间隔，在卷积部分选择 IR。

2. 选择 `Convolution` 或 `Algorithm` 单独调整一个引擎。此时 `Blend` 不生效。

3. `Serial` 将卷积输出送入算法引擎。`Blend` 为 **0/100** 时，算法输出仍带有 IR 的影响。

![卷积与算法信号路径](./assets/diagram.svg)

4. `Parallel` 将输入分别送至两个引擎。`Blend` 从 **100/0** 的纯卷积过渡到 **0/100** 的纯算法混响。

5. 用 `Decay` 调节尾音长度。`Dry/Wet` 混合双引擎结果与原声，返送轨道上可设为 **100%**。
