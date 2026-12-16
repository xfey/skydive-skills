---
name: reaper-routing-matrix
title: "路由矩阵与硬件输出"
description: "读懂轨道交叉点，把独立监听混音送到指定声卡输出对。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["路由矩阵", "硬件输出", "监听混音"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 49"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=49"
  - title: "REAPER Videos · The Routing Matrix"
    url: "https://www.reaper.fm/videos.php#oAfF6lNlMQk"
---

# 路由矩阵与硬件输出

1. 用 `View > Routing Matrix` **⌥R**（**Alt+R**）打开矩阵。默认行是源，列是目标。悬停在格子上确认两端。

2. 点击空的轨道交叉格建立发送。右键点已占用的格子，调节电平、声像、通道和发送模式。

3. 做独立监听时，把各源轨所在行接到监听总线列。各路选 `Pre-Fader (Post-FX)`，用发送电平配比。

![源与目标的交叉点](./assets/diagram.svg)

4. 在 `Preferences > Audio > Device` 启用所需硬件输出。在矩阵中找到对应列，也可打开总线的 `Route > Add new hardware output…`。

5. 把总线音频 1/2 映射到声卡输出 3/4。硬件发送设为推子后，总线推子即可控制监听音量。

6. 若监听总线只送这对接口，取消它到主控的发送。再检查主控行是否也接到了这对接口。
