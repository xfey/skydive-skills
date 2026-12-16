---
name: ableton-live-return-sends
title: "返送轨道、Pre/Post 与 Sends Only"
description: "跨轨共享效果器，或按返送轨道选择取信号点，建立独立于推子的监听混音。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["返送轨道", "Pre/Post", "Sends Only"]
sources:
  - title: "Ableton · Live 12 · 混音"
    url: "https://www.ableton.com/zh-cn/live-manual/12/mixing/#return-tracks-and-the-main-track"
  - title: "Ableton · Live 12 · 路由和 I/O 接口"
    url: "https://www.ableton.com/zh-cn/live-manual/12/routing-and-i-o/"
  - title: "Ableton · Live 12 · Live 键盘快捷键"
    url: "https://www.ableton.com/zh-cn/live-manual/12/live-keyboard-shortcuts/"
---

# 返送轨道、Pre/Post 与 Sends Only

每条返送轨道的 Pre/Post 设置由所有送入该轨的发送共用。各源轨的发送量独立。

1. 选择【创建 > 插入返送轨道】或按 **⌥⌘T**（**Ctrl+Alt+T**）。加载共用效果器，并行处理时设为全湿。

2. 在【查看 > 混音器控制】显示 `Sends`。调高各源轨对应发送量，用返送推子控制合并后的电平。

3. 将返送的开关设为 `Post`，跟随源轨音量、声像和轨道开关。`Pre` 在这些控制之前取信号。

![发送与混音器的位置关系](./assets/diagram.svg)

4. 独立监听混音使用 Pre，并将返送轨道路由到单独的硬件输出。

5. 在源轨选择 `Audio To > Sends Only` 关闭直达输出。返送轨道的发送默认禁用，右键单击可逐一启用。
