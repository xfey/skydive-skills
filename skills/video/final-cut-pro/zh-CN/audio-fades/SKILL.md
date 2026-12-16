---
name: final-cut-pro-audio-fades
title: "淡入淡出控制柄、曲线与音频交叉淡化"
description: "用媒体余量或展开后的音频重叠平滑过渡。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["交叉淡入淡出", "淡入淡出控制柄", "媒体余量"]
sources:
  - title: "Apple · 使音频淡入淡出"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver39580fed/mac"
  - title: "Apple · 使音频交叉淡入淡出"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver66d503b23/mac"
---

# 淡入淡出控制柄、曲线与音频交叉淡化

淡入淡出控制柄独立于主音量线，控制片段两端。

1. 将指针移到波形上角，向内拖动淡入淡出控制柄。按住 **⌃** 点按控制柄选择线性、S 曲线、+3 dB 或 −3 dB。

2. 默认 +3 dB 曲线淡入时先快后慢。线性保持固定变化速率。中点可听出两段叠加后是否凹陷或突起。

![重叠增益曲线，出片段、入片段、重叠区](./assets/diagram.svg)

3. 选择相邻片段并用“修改 > 调整音频淡入淡出 > 交叉淡入淡出”（**⌥T**）。剪切点外的媒体余量提供重叠。

4. 若需非对称过渡，按 **⌃S** 展开音频，手动重叠边缘，分别拖动两个控制柄。画面剪切点保持不变。
