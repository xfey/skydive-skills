---
name: fl-studio-delay-compensation
title: "自动与手动延迟补偿"
description: "对齐延迟轨道，校正插件报告的延迟，区分录音放置偏移。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["自动延迟补偿", "轨道延迟", "输入延迟"]
sources:
  - title: "Image-Line · Mixer Track Effects"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/mixer_trackprops.htm"
  - title: "Image-Line · Mixer Menu"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/mixer_mixermenu.htm"
---

# 自动与手动延迟补偿

1. 打开【混音器（**F9**）菜单 > 插件延迟补偿 > 自动】。自动补偿读取处理延迟，推迟较快的信号路径使输出对齐。

2. 悬停在效果槽上从提示栏读取报告延迟。轨道时钟显示橙色表示检测到延迟。调整前瞻或过采样后可再次查看。

3. 点击轨道延迟时钟手动补偿。选择按采样数设置可精确偏移。48 kHz 下 48 个采样点等于 1 毫秒。手动偏移与自动补偿叠加。

![直达 → 较早路径 · 插件延迟 → 较晚路径 · 自动补偿 → 瞬态对齐](./assets/diagram.svg)

4. 若插件持续报告错误，可用【插件封装器设置 > 信息 > 延迟】。逐插件校正能为【补偿自动控制】确定延迟在效果链内的位置。

5. 录音剪辑的落点使用独立的输入延迟补偿。正的录音补偿值使偏晚的录音左移。音频缓冲大小则影响监听延迟。
