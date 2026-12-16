---
name: audacity-equalizers
title: "曲线均衡、语音低频衰减与图形均衡"
description: "拖动控制点绘制频响，调用语音低频衰减预设，或调节固定频段。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["过滤曲线 EQ", "图形均衡器", "语音低滚降", "高通滤波器"]
sources:
  - title: "Audacity Manual · Filter Curve EQ"
    url: "https://manual.audacityteam.org/man/filter_curve_eq.html"
  - title: "Audacity Manual · Graphic EQ"
    url: "https://manual.audacityteam.org/man/graphic_eq.html"
  - title: "Audacity Manual · High-Pass Filter"
    url: "https://manual.audacityteam.org/man/high_pass_filter1.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 曲线均衡、语音低频衰减与图形均衡

曲线可自由选择转折频率。图形滑块围绕固定中心频率调节增益。

1. 打开 `效果器 > 均衡器与过滤器 > 过滤曲线 EQ`。点 `变平坦` 回到 0 dB 基线。在目标频段两边加锚点，保持相邻频率。

2. 单击曲线加点。横拖改频率，纵拖改增益。拖出图表即可删除控制点。

3. 在 `预设和设置 > 出厂预设 > 语音低滚降` 调用语音起始曲线。调整低频端以免削弱所需基频。

![过滤曲线 EQ 锚点 · 衰减 · 锚点，语音低频衰减 压低低频，图形均衡器 固定频段](./assets/diagram.svg)

4. 要明确指定截止频率和斜率，用同组的 `高通滤波器`。斜率越陡，截止频率以下衰减越多。

5. `图形均衡器` 使用固定频带。联动调整相邻滑块可形成宽搁架。即使其他频段不变，提升也会占用峰值余量。
