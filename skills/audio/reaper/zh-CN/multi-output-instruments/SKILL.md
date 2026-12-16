---
name: reaper-multi-output-instruments
title: "多输出乐器与 MIDI 输入分配"
description: "为乐器各输出对建立独立返回轨，用 MIDI 通道指定声部。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["虚拟乐器", "多通道", "独立输出", "MIDI"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 340"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=340"
  - title: "Cockos · REAPER User Guide 7.86 · p. 73"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=73"
---

# 多输出乐器与 MIDI 输入分配

1. 选 `Insert > Virtual instrument on new track…`，加载多输出 VSTi。接受路由提示即可自动建立返回轨。

2. 已有乐器时，在轨道效果链右键点乐器名，选 `Build multichannel routing for output of selected FX…`。同一配置只需建立一次。

3. 打开乐器轨 `Route`。生成的发送把乐器输出 1/2、3/4 等分别送到不同轨道的 1/2。

![一个乐器，三条返回轨](./assets/diagram.svg)

4. 在乐器内部混音器为各声部分配不同输出。若都走第一对，其余返回轨没有信号。

5. 若 1/2 已经送入返回轨，检查宿主轨是否还有一路直达主控的重复信号。分别在返回轨调增益、声像和效果。

6. 需要独立音符轨时右键点乐器，选 `Build 16 channels of MIDI routing to this track`。各声部的 MIDI 接收通道和音频输出对分别指定。
