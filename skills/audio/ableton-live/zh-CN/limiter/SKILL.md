---
name: ableton-live-limiter
title: "Limiter 上限、Maximize 与声道联动"
description: "设置峰值处理方式，联动两声道的衰减，权衡前瞻时间与延迟。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["Limiter", "True Peak", "Maximize"]
sources:
  - title: "Ableton · Live 12 · Live 音频效果器参考"
    url: "https://www.ableton.com/zh-cn/live-manual/12/live-audio-effect-reference/#limiter"
---

# Limiter 上限、Maximize 与声道联动

用 Limiter 控制最终峰值时，将其放在总轨道装置链末端。后续增益仍可能使输出超过上限。

1. 用 `Ceiling` 指定最高输出，提高 `Input Gain` 使信号触发限幅。`GR` 显示衰减量。

2. 打开 `Maximize` 后，降低 `Threshold` 提升响度，用 `Output` 指定输出上限。两者取代 Ceiling 与 Input Gain。

3. `Standard` 常规限幅，`Soft Clip` 在接近上限时增加饱和，`True Peak` 考虑采样点之间的峰值。

![峰值控制与恢复](./assets/diagram.svg)

4. 将 `Routing` 设为 `L/R` 或 `M/S`。`Link` 为 **100%** 时两路共用衰减量，**0%** 时独立响应。

5. `Lookahead` 可选 **1.5、3 或 6 毫秒**，越长延迟越大。`Release` 控制恢复时间，`Auto` 随输入自动调整。
