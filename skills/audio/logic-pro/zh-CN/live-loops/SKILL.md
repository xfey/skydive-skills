---
name: logic-pro-live-loops
title: "实时循环乐段的触发时机与演奏录音"
description: "量化单元格与场景的启动时机，切回时间轴并将演奏录成片段。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["实时循环乐段", "量化开始", "单元格", "场景"]
sources:
  - title: "Apple · Logic Pro · 开始和停止播放单元格"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpb461e752/mac"
  - title: "Apple · Logic Pro · 实时循环乐段网格与轨道区域的交互方式"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp0952ea48/mac"
  - title: "Apple · Logic Pro · 录制实时循环乐段演奏"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp1bc339cf/mac"
---

# 实时循环乐段的触发时机与演奏录音

横向一行共用一条轨道及其通道条，纵向一个场景可以同时触发多条轨道。

1. 点按轨道头上方的实时循环乐段网格和轨道区域按钮，同时显示两种视图。将片段拖到兼容轨道的空单元格。

2. 在网格右上角设“量化开始”。选一小节时，排队的单元格闪烁到下个小节再启动。关闭则立即启动。

3. 按住 Control 点按单元格，选 `播放 > 量化开始` 覆盖网格设置。整列启动时使用场景触发器的量化设置。

![下一小节启动排队场景](./assets/diagram.svg)

4. 启动单元格会接管该轨道。点按分隔栏上指向轨道区域的箭头，让这一行恢复播放时间轴片段。

5. 打开“启用演奏录音”（**⌃P**），关闭循环后按 **R**。触发场景或单元格再停止，轨道区域会出现可编辑的演奏片段。
