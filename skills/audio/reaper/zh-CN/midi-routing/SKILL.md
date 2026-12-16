---
name: reaper-midi-routing
title: "MIDI 总线筛选与 JSFX 通道映射"
description: "按来源通道筛选事件，重映射目标通道并送入指定乐器。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["MIDI 总线", "通道", "JSFX", "路由"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 356"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=356"
  - title: "REAPER Videos · Creating MIDI Sends"
    url: "https://www.reaper.fm/videos.php#YTQVIHPKzc0"
---

# MIDI 总线筛选与 JSFX 通道映射

1. 从 MIDI 源轨拖动 `Route` 到乐器轨。发送的 `Audio` 设为 `None`，打开 `MIDI` 两侧选择器。

2. 左侧筛选来源。选择通道 2 可排除其他通道事件。`All` 接受所选总线上的所有通道。

3. 右侧映射通过的事件。2 → 5 将通道 2 事件改送通道 5。目标选 `All` 保留原通道。

![先筛选，再映射](./assets/diagram.svg)

4. 需要更多独立数据流时再指定总线。每条总线有 16 个通道。路由中的 `4/2` 表示总线 4 的通道 2。

5. 打开接收乐器的引脚连接器，进入 `I/O > MIDI input` 选择接收总线。插件通常默认监听总线 1。

6. 在 `FX` 搜索 `MIDI Router/Transpose` 或 `MIDI Transpose Notes`。把 JSFX 放在合成器前并匹配 MIDI 总线，先处理音符再合成声音。
