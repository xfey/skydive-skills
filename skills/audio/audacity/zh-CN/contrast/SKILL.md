---
name: audacity-contrast
title: "前景与背景的 RMS 电平差"
description: "比较代表性选区，按 WCAG 1.4.7 的背景声音条件核对 20 dB 电平差。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["对照", "方均根", "WCAG 1.4.7"]
sources:
  - title: "Audacity Manual · Contrast"
    url: "https://manual.audacityteam.org/man/contrast.html"
  - title: "Audacity Manual · Analyze Menu"
    url: "https://manual.audacityteam.org/man/analyze_menu.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 前景与背景的 RMS 电平差

对照分析比较均方根电平。短促高峰难以代表持续背景声的强度。

1. 选择有代表性的前景语音并打开 `分析 > 对照`。测量区间不要包含很长的前置静音。

2. 在 `前景` 行点 `测量选区`。时间字段显示测量范围，修改选区需在轨道上操作。

3. 选择处于实际混音电平的纯背景段。在 `背景` 行点 `测量选区`。背景更响时差值为负。

![前景 −18 dB RMS，背景 −41 dB RMS，对照结果 23 dB ≥ 20 dB](./assets/diagram.svg)

4. 查看 `对照结果`。用前景减背景。−18 dB 减 −41 dB 得 23 dB，高于工具的 20 dB 通过线。

5. 改动电平后重新测量对应行。`导出` 可写出结果。该比较只代表已选区间。
