---
name: ableton-live-auto-filter
title: "Auto Filter 截止频率调制"
description: "结合谐振滤波、立体声 LFO 运动和输入电平驱动的包络扫频。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["Auto Filter", "LFO", "包络跟随器"]
sources:
  - title: "Ableton · Live 12 · Live 音频效果器参考"
    url: "https://www.ableton.com/zh-cn/live-manual/12/live-audio-effect-reference/#auto-filter"
---

# Auto Filter 截止频率调制

在【音频效果器 > Auto Filter】中，截止频率是振荡器与包络调制共同的起点。

1. 选择滤波器类型。用 `Freq` 定位截止频率，提高 `Res` 强调附近频率。低通衰减高频，高通衰减低频。

2. 设置 LFO 波形和 `Rate`，选择赫兹或节拍单位。提高 LFO 调制量扩大扫频范围。

3. `Phase` 错开左右同速振荡器的相位。**180°** 时正弦波一侧到达波峰，另一侧到达波谷。`Spin` 改变两侧速率差。

![截止频率如何移动](./assets/diagram.svg)

4. 用 `Envelope` 的正负和大小指定方向与深度。缩短启动时间可快速响应瞬态，释放时间控制输入变弱后的回落。

5. 展开侧链并启用 `External`，从另一轨驱动包络。滤波器跟随外部信号运动，处理的仍是本轨输入。
