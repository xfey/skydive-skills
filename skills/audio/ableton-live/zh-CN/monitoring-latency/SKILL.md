---
name: ableton-live-monitoring-latency
title: "延迟补偿与低延迟监听"
description: "区分播放同步、输入监听延迟与录制 Clip 中保留的时序。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["延迟补偿", "监听时减少延迟", "Keep Latency"]
sources:
  - title: "Ableton · Live 12 · 使用乐器与效果器"
    url: "https://www.ableton.com/zh-cn/live-manual/12/working-with-instruments-and-effects/#device-delay-compensation"
  - title: "Ableton · Live 12 · 路由和 I/O 接口"
    url: "https://www.ableton.com/zh-cn/live-manual/12/routing-and-i-o/"
  - title: "Ableton · Live 12 · 混音"
    url: "https://www.ableton.com/zh-cn/live-manual/12/mixing/"
---

# 延迟补偿与低延迟监听

装置延迟补偿通过延后较快路径来对齐各路信号。因此复杂 Set 中本来最快的监听路径也可能变慢。

1. 混音回放时开启【选项 > 延迟补偿】保持同步。关闭后轨道延迟控制也会停用。

2. 在补偿开启时启用【选项 > 监听时减少延迟】，免去输入监听轨道为对齐其他轨道而增加的等待。

3. 此时监听轨道可能早于仍在补偿的返送轨道。本轨前瞻装置和音频接口缓冲区仍会引入延迟。

![两路信号的相对时序](./assets/diagram.svg)

4. 软件监听可用 `In` 或预备录制下的 `Auto`。右键单击监听按钮，用【在录制音频中保留监听延迟】保留通过 Live 听到的时序。

5. 直接通过硬件监听时用 `Off` 避免重复监听。回到混音播放时关闭监听时减少延迟，恢复各路对齐。
