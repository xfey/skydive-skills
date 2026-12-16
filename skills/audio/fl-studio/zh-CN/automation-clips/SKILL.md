---
name: fl-studio-automation-clips
title: "创建自动控制剪辑与限定范围"
description: "访问原生或 VST 参数，用最小值和最大值缩放剪辑输出。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["自动控制剪辑", "上次调节", "最小值与最大值"]
sources:
  - title: "Image-Line · Automation Clips - Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist_automationclip.htm"
  - title: "Image-Line · Linking External Controllers"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/automation_linking.htm"
---

# 创建自动控制剪辑与限定范围

1. 在播放列表（**F5**）先按 **⌘**（**Ctrl**）拖选标尺时间范围以确定剪辑长度。右键点击原生旋钮 >【创建自动控制剪辑】。

2. 对 VST/AU 参数，移动后立即选择【工具 > 上次调节 > 创建自动控制剪辑】。调整其他控件会替换上次目标。

3. 若插件未报告该动作，打开【插件封装器菜单 > 浏览参数】。在浏览器右键点击公开的参数并创建剪辑。

![时间线 → 标尺选区 · 0–100% → 全范围 · 25–75% → 缩放输出](./assets/diagram.svg)

4. 双击自动控制剪辑打开编辑器。最小值和最大值把包络底端和顶端映射到目标归一化范围内的较小区间。

5. 最小值 25%、最大值 75% 时，包络中点输出 50%。对数频率旋钮会到达行程中点，对应的赫兹值可能不同于算术平均值。
