---
name: fl-studio-score-log
title: "从乐谱日志恢复演奏音符"
description: "把最近的键盘或 MIDI 演奏恢复到样式，保留各音符的通道归属。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["乐谱日志", "转储乐谱日志", "MIDI"]
sources:
  - title: "Image-Line · Tools menu"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/menu_tools.htm"
  - title: "Image-Line · Patterns menu"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/menu_patterns.htm"
---

# 从乐谱日志恢复演奏音符

1. 选择【样式 > 查找下一个空样式】（**F4**），用独立样式接收恢复的音符。工具栏样式选择器决定目标。

2. 打开【工具 > 将乐谱日志转储到所选样式】。即使未开启录制，日志也会捕获外接 MIDI 和打字键盘演奏。

3. 选择最近 2、5、10、20 或 30 分钟。从执行命令时刻向前回溯，较长时间段也会包含之前的演奏。

![30 分钟 → 滚动缓存 · 通道 A → 选定时间段 · 通道 B → 独立乐谱](./assets/diagram.svg)

4. 按 **F6** 查看演奏过的各通道，用 **F7** 打开各自的乐谱。音符按原通道写入同一样式，重新对齐时应保持各声部相对时序。

5. 超过 30 分钟的旧事件滚出缓存。清空日志或重启 FL Studio 会清空缓存。转储后保存工程即可保留恢复的乐谱。
