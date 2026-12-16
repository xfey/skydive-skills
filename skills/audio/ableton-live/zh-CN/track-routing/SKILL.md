---
name: ableton-live-track-routing
title: "轨道输入输出、监听模式与取信号位置"
description: "选择源轨道的取信号位置，并控制接收轨何时以输入替代 Clip 播放。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["路由", "监听", "Pre FX", "Post Mixer"]
sources:
  - title: "Ableton · Live 12 · 路由和 I/O 接口"
    url: "https://www.ableton.com/zh-cn/live-manual/12/routing-and-i-o/"
  - title: "Ableton · Live 12 · Live 键盘快捷键"
    url: "https://www.ableton.com/zh-cn/live-manual/12/live-keyboard-shortcuts/"
---

# 轨道输入输出、监听模式与取信号位置

上方路由选择器指定来源或目标，下方选择器指定通道或内部取信号点。

1. 按 **⌥⌘I**（**Ctrl+Alt+I**）显示输入/输出。在接收音频轨道的 `Audio From` 选择源轨道。

2. 选择 `Pre FX` 获取源装置链前的音频。`Post FX` 获取装置处理后的音频，不受源推子变化影响。

3. `Post Mixer` 还会跟随源混音器。用接收轨的 `Audio To` 继续指定输出目标。

![输入 → 装置 → 混音器](./assets/diagram.svg)

4. 监听设为 `In` 时始终传递输入并抑制本轨 Clip。`Auto` 在预备录制时监听输入，播放 Clip 时切回 Clip。

5. `Off` 允许录制输入但不把输入转送到输出，适合硬件直通监听或避免路由信号重复发声。
