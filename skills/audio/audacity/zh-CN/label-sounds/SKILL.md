---
name: audacity-label-sounds
title: "标示声音与旧版静音检测"
description: "用电平阈值与时长限制检测停顿，框出声音或标记空隙。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["标示声音", "最小无声时长", "标签类型"]
sources:
  - title: "Audacity Manual · Label Sounds"
    url: "https://manual.audacityteam.org/man/label_sounds.html"
  - title: "Audacity Manual · Silence Finder"
    url: "https://manual.audacityteam.org/man/silence_finder.html"
  - title: "Audacity Manual · Sound Finder"
    url: "https://manual.audacityteam.org/man/sound_finder.html"
  - title: "Audacity Manual · Analyze Menu"
    url: "https://manual.audacityteam.org/man/analyze_menu.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 标示声音与旧版静音检测

`标示声音` 接替了旧版 Silence Finder 和 Sound Finder 分析工具。标记不会缩短音频。

1. 选中音轨，执行 `分析 > 标示声音`。排除已有标签轨，可将结果放到独立轨道。

2. 将 `阈值电平（dB）` 设在底噪之上。越接近零，越多弱信号会被视为静音。`阈值测量值` 可选峰值、平均值或 RMS 检测。

3. 提高 `最小无声时长` 可避免在短暂低谷拆段。`最小标签间隔` 将过密的声音归组。标签文字中用 ## 生成两位编号。

![声前指向 起音点，声音周围区域 框选声音，声音之间区域 标记间隙](./assets/diagram.svg)

4. 要得到旧版静音检测式的分段点，将 `标签类型` 设为 `声前指向`。`最长前置无声片段` 限定标记可提前多少。

5. 用 `声音周围区域` 获得旧版声音检测式的区间，并设置前后余量。`声音之间区域` 则标出声音之间的空隙。
