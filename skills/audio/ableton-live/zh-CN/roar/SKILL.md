---
name: ableton-live-roar
title: "Roar 塑波器路由与调制"
description: "按信号路径、频段或立体声分量分配失真级，并调制塑波曲线。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["Roar", "塑波器", "路由"]
sources:
  - title: "Ableton · Live 12 · Live 音频效果器参考"
    url: "https://www.ableton.com/zh-cn/live-manual/12/live-audio-effect-reference/#roar"
---

# Roar 塑波器路由与调制

在【音频效果器 > Roar】中，`Drive` 控制进入塑波器的信号强度。每一级都有独立失真曲线和处理量。

1. 从 `Single` 开始。拖动塑波器显示区调整 `Amount`，用 `Bias` 使正负半周产生不对称响应。

2. `Serial` 混合第一级输出与连续经过两级的输出。`Parallel` 用 `Blend` 混合同一输入分别处理后的两路结果。

3. `Multi Band` 用 Low 和 High 两个分频点分出三段。`Mid Side` 分别处理中间和两侧。

![各级塑波器的输入](./assets/diagram.svg)

4. `Feedback` 路由分开处理新输入与回授信号。改变回授级会影响后续重复的声音。

5. 展开 `Modulation`，在 `Matrix` 中把 LFO 或包络分配给某级参数。用 `Output` 匹配输出，再设总 `Dry/Wet`。
