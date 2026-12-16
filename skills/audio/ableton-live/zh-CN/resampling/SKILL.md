---
name: ableton-live-resampling
title: "重采样总轨道输出"
description: "在内部录制当前混音，或单独录制某轨指定位置的信号。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["重采样", "总轨道", "Audio From"]
sources:
  - title: "Ableton · Live 12 · 路由和 I/O 接口"
    url: "https://www.ableton.com/zh-cn/live-manual/12/routing-and-i-o/#resampling"
  - title: "Ableton · Live 12 · 录制新 Clip"
    url: "https://www.ableton.com/zh-cn/live-manual/12/recording-new-clips/"
---

# 重采样总轨道输出

`Resampling` 实时录下总轨道输出，包含总轨道处理。录制期间 Live 会抑制录音轨自身的输出。

1. 按 **⌘T**（**Ctrl+T**）插入音频轨道，显示输入/输出，选择 `Audio From > Resampling`。

2. 将监听设为 `Off`，启用录音轨的预备录制。用源轨独奏和静音决定进入总轨道的信号。

3. 单击 Session 空插槽的录音按钮，或开启 Arrangement 录音并录取所需时段。

![录音轨接收的内容](./assets/diagram.svg)

4. 停止并关闭预备录制。回放时录好的 Clip 会再次经过输出路径。若会重复处理，可将该轨直接送至硬件输出。

5. 只录一路时，在 `Audio From` 选择该轨及 `Post FX` 等取信号点。保存工程后，重采样文件位于 `Samples/Recorded`。
