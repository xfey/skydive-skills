---
name: fl-studio-strum
title: "扫弦器时序与力度"
description: "向上或向下错开和弦起音，单独调整音尾。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["扫弦器", "力度", "保留终点"]
sources:
  - title: "Image-Line · Piano roll Strum Tool"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/pianoroll_strum.htm"
  - title: "Image-Line · Piano roll Menu"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/pianoroll_menu.htm"
---

# 扫弦器时序与力度

1. 在钢琴卷帘（**F7**）选中纵向堆叠的音符，打开【工具 > 扫弦】（**⌥S**，**Alt+S**）。Start 下的 Time 错开和弦内的起音。

2. Time 为正从最低音开始，为负从最高音开始。Tension 为正使扫弦逐渐加速，负值使其减速。

3. Start 下的 Velocity 设置扫弦力度走势。正值使后续音符逐个减弱，旁边的 Tension 改变力度变化速率。

![正值 → 从低到高 · 负值 → 从高到低 · 保留终点 → 同时结束](./assets/diagram.svg)

4. 开启 Preserve end，较晚开始的音符缩短以保留原终点。End 下的 Time 仍可单独错开释放时间。

5. 用 Alternate direction 交替改变方向。Chop chords 在新和弦起点切开重叠音，形成新一轮扫弦。点击【接受】应用。
