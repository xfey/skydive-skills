---
name: logic-pro-track-stacks
title: "轨道堆栈中的文件夹堆栈与总和堆栈"
description: "区分 VCA 联动和共用音频通路，并从主轨道叠奏多个软件乐器。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["Track Stack", "轨道堆栈", "文件夹堆栈", "总和堆栈"]
sources:
  - title: "Apple · Logic Pro · Track Stack 概览"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp9bc4b63d/mac"
  - title: "Apple · Logic Pro · 创建和编辑 Track Stack"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp5bafa811/mac"
---

# 轨道堆栈中的文件夹堆栈与总和堆栈

两种 Track Stack 都可将子轨道折叠在主轨道下，只有总和堆栈会创建共用音频子组。

1. 选择多个轨道头，按 **⇧⌘D**（`轨道 > 创建 Track Stack`），选择类型并点按“创建”。

2. “文件夹堆栈”保留现有输出。主轨道 VCA 联动控制子轨道的相对电平、静音和独奏。

3. “总和堆栈”将输出送到连接主辅助通道条的总线。在主轨道插入压缩器即可按混合后的电平触发压缩。

![文件夹 VCA 与总和总线](./assets/diagram.svg)

4. 在总和堆栈主轨道演奏或录制 MIDI，可同时触发各软件乐器子轨道。独立声部的片段放在相应子轨道上。

5. 将子轨道输出改到立体声输出后，即使轨道头仍缩进，信号也会绕过主辅助通道。用发送可并行接到另一目的位置。
