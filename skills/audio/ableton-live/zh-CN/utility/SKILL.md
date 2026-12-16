---
name: ableton-live-utility
title: "Utility 增益分配、立体声宽度与低频单声道"
description: "在装置链指定位置控制电平，单听两侧信号，仅将低频转为单声道。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["Utility", "Bass Mono", "立体声宽度", "DC"]
sources:
  - title: "Ableton · Live 12 · Live 音频效果器参考"
    url: "https://www.ableton.com/zh-cn/live-manual/12/live-audio-effect-reference/#utility"
---

# Utility 增益分配、立体声宽度与低频单声道

把 `Utility` 放到处理器前调节输入强度，放到后面修正输出。轨道音量推子仍可独立混音。

1. `Gain` 自动化范围为 **−∞ 至 +35 dB**。在延迟器前用 `Mute` 切断新输入，已有回声可继续衰减。

2. 立体声输入时，`Width` 为 **0%** 合并为单声道，**100%** 保留原声场，更高值强调左右差异。

3. 右键单击 Width 切换到 `M/S Balance`。**100M** 只听中间，**100S** 只听两侧。单选左或右声道会禁用宽度控制。

![不同频率的立体声宽度](./assets/diagram.svg)

4. 启用 `Bass Mono`，在 **50–500 Hz** 内选择分频点。开启 `Bass Mono Audition` 单听受影响的低频。

5. `DC` 滤除直流偏移和极低的次声频率。两个相位开关可分别反转左右声道极性。
