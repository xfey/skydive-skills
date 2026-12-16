---
name: reaper-track-wiring
title: "轨道接线图与发送手柄"
description: "沿效果链追踪连线，从轨道框的三个位置建立发送。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["轨道接线图", "效果链", "路由"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 52"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=52"
  - title: "Cockos · REAPER User Guide 7.86 · p. 51"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=51"
---

# 轨道接线图与发送手柄

1. 打开 `View > Track Wiring`，或在 **?** 的 `Main` 中运行 `View: Show track wiring diagram`。拖动轨道框标题，将交错的路径分开。

2. 沿着框间连线追踪信号。点击效果器名称打开插件，通过引脚连接器检查轨道内部的通道分配。

3. 将指针移入源轨框，左侧出现小加号。从首个效果旁的加号拖到目标轨，建立效果前发送。

![拖动加号建立发送](./assets/diagram.svg)

4. 从 `Fader` 旁的加号拖出，获取已处理的推子前音频。直接点 `Fader` 文字会打开完整的轨道路由窗口。

5. 从 `Master` 旁的加号拖出，建立跟随声像和电平的推子后发送。松开鼠标的位置决定接收轨。

6. 点击已有路径上的 `Send` 调节发送。若主控收到两份相同信号，同时追踪父级连线和手动发送。
