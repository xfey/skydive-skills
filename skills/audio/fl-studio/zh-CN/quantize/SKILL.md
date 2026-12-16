---
name: fl-studio-quantize
title: "快速量化与律动模板"
description: "独立吸附起点或终点，按比例混入模板时序与力度。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["快速量化", "律动模板", "起始时间"]
sources:
  - title: "Image-Line · Piano roll Quantizer"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/pianoroll_qnt.htm"
  - title: "Image-Line · Piano roll Menu"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/pianoroll_menu.htm"
  - title: "Image-Line · Keyboard & Mouse Shortcuts"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/basics_shortcuts.htm"
---

# 快速量化与律动模板

1. 在钢琴卷帘（**F7**）选中音符并设置主吸附间隔。【工具 > 快速量化】（**⌥⌘Q**，**Ctrl+Q**）对齐起点和音长。未选音符时作用于整份乐谱。

2. 按 **⇧Q** 仅快速量化起点并保留音长。选择【工具 > 量化】（**⌥Q**，**Alt+Q**）可预览不同强度。

3. 从律动模板文件夹载入乐谱。调高 Start time 使起点更接近模板，调高 Sensitivity 将偏离目标较远的音符也纳入处理。

![原始 → 起点有偏差 · 只移起点 → 音长不变 · 完整网格 → 两端对齐](./assets/diagram.svg)

4. 【保留时长】使音尾随起点移动，【保留结束时间】固定音尾。要吸附音长或结束位置，可选【量化时长】或【量化结束时间】。

5. 将 Levels 下的 VEL 左转保留原奏重音，右转引入模板力度。点击【接受】应用预览。
