---
name: ableton-live-sidechain
title: "Compressor 与 Glue Compressor 侧链闪避"
description: "过滤外部触发信号，控制另一轨道的衰减深度和恢复时间。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["Compressor", "Glue Compressor", "侧链均衡器"]
sources:
  - title: "Ableton · Live 12 · Live 音频效果器参考"
    url: "https://www.ableton.com/zh-cn/live-manual/12/live-audio-effect-reference/"
  - title: "Ableton · Live 12 · 路由和 I/O 接口"
    url: "https://www.ableton.com/zh-cn/live-manual/12/routing-and-i-o/"
---

# Compressor 与 Glue Compressor 侧链闪避

将压缩器放在需要降低音量的轨道上。外部输入控制衰减量，不会混入可听输出。

1. 展开标题栏三角按钮。在 Compressor 开启 `External` 并从 `Source` 选择轨道，在 Glue Compressor 开启 `Sidechain`。`Post FX` 不跟随源推子，`Post Mixer` 跟随。

2. 将侧链区的 `Mix` 或 `Dry/Wet` 设为 **100%**，只用外部信号触发。`SC Gain` 或侧链 `Gain` 调整触发电平。

3. 启用侧链均衡器（Compressor 的 `SC Filter`）。点击耳机按钮单听触发频段，调好后退出监听。

![触发信号与实际增益](./assets/diagram.svg)

4. 降低 `Threshold` 直到出现衰减。提高 `Ratio` 增强压缩，用 `Attack` 控制启动，用 `Release` 控制两次触发之间的恢复。

5. Glue 的 `Range` 限制最大压缩量，设为 **0 dB** 时不压缩。主面板 `Dry/Wet` 混合处理后音频与原声，独立于侧链检测。
