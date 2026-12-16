---
name: fl-studio-edison-record
title: "Edison 录音、标记与传送"
description: "按电平或播放状态触发录音，标记范围，将选区拖入剪辑或采样器。"
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["Edison", "输入触发", "播放触发", "区域"]
sources:
  - title: "Image-Line · Edison - Recording options"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Edison_2.htm"
  - title: "Image-Line · Edison - Menu buttons"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Edison_3.htm"
  - title: "Image-Line · Edison"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/Edison.htm"
---

# Edison 录音、标记与传送

1. 在录音插入轨打开【混音器（**F9**） > 效果槽 > Edison】，选择声卡输入。Edison 从所在槽取音，包含上方的效果。

2. 选择 Now，点击 Edison 录音按钮立即开始。使用 On input 时，在预备录音前纵拖峰值表设置触发阈值。

3. On input 越过阈值后开始录制。Input 遇静音暂停。On play 等待宿主播放，在播放起点和循环返回处插入标记。

![输入触发 → 越过阈值 · 播放触发 → 循环标记 · 区域 → 传送选区](./assets/diagram.svg)

4. 停止录音并拖选波形。按 **M** 在选区起点添加标记，按 **⌥M**（**Alt+M**）创建包含两端边界的区域。

5. 从【拖动 / 复制采样】拖到播放列表行或采样器通道。**⇧C** 把选区作为音频剪辑发送到播放列表。没有选区时发送完整录音。
