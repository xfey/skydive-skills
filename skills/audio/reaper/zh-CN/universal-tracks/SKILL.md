---
name: reaper-universal-tracks
title: "通用轨道、媒体与总线"
description: "用同一种轨道播放文件、接入乐器、承载视频或接收发送信号。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["通用轨道", "输入", "效果链", "路由"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 59"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=59"
  - title: "REAPER Videos · Creating New Tracks"
    url: "https://www.reaper.fm/videos.php#Y8PgOA1zAwA"
  - title: "Cockos · REAPER User Guide 7.86 · p. 405"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=405"
---

# 通用轨道、媒体与总线

1. 用 `Track > Insert new track` **⌘T**（**Ctrl+T**）新建轨道。双击名称栏命名。轨道用途改变后，控制面板仍然相同。

2. 定位编辑光标，用 `Insert > Media file…` 导入音频或视频。编排区里的矩形是媒体对象，有独立的起点和长度。

3. 用 `View > Video` 查看画面。轨道推子控制视频的音量，画面处理可在轨道效果链中添加 `Video processor`。

![同一种轨道](./assets/diagram.svg)

4. 选 `Insert > New MIDI item`，双击对象写入音符。点 `FX` 加载 `ReaSynth` 等合成器，把音符转换为声音。

5. 把音频效果器放在乐器之后。乐器前的效果器只能处理轨道上已有的音频，此时合成器尚未输出声音。

6. 用作总线时可让编排区保持空白。打开 `Route > Add new receive…` 选择来源轨道，接收的音频会经过总线效果链和推子。
