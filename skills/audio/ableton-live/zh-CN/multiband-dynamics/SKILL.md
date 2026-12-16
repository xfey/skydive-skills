---
name: ableton-live-multiband-dynamics
title: "Multiband Dynamics 与 OTT 式压缩"
description: "用 Below 和 Above 阈值分别调整各频段的弱信号和强信号。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["Multiband Dynamics", "OTT", "向上压缩"]
sources:
  - title: "Ableton · Live 12 · Live 音频效果器参考"
    url: "https://www.ableton.com/zh-cn/live-manual/12/live-audio-effect-reference/#multiband-dynamics"
---

# Multiband Dynamics 与 OTT 式压缩

OTT 式处理对多个频段同时使用低阈值以下的向上压缩和高阈值以上的向下压缩。

1. 从音频效果器加载 `Multiband Dynamics`。设置 `Low` 和 `High` 分频点，用各段 `Solo` 单听范围。

2. 水平拖动色块边缘调整阈值。按住 **⌘**（**Ctrl**）拖动联动各段，按住 **⌥**（**Alt**）拖动联动同一段的两侧阈值。

3. 在左侧 `Below` 色块内部向上拖动可抬升低电平，向下则向下扩展。双击恢复默认比例。

![分频与输入输出关系](./assets/diagram.svg)

4. 在右侧 `Above` 色块内部向下拖动压缩峰值，向上则向上扩展。两阈值之间的信号不受这些比例影响。

5. 切换 **T/B/A** 查看时间、低于阈值或高于阈值的参数。`Time` 同时缩放启动和释放，`Amount` 控制整体动态处理强度。
