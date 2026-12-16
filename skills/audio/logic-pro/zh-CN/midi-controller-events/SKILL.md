---
name: logic-pro-midi-controller-events
title: "MIDI 控制器区域与事件列表数值"
description: "图形化编辑连续控制器数据，按编号单独处理踏板或调制事件。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["MIDI CC", "事件列表", "延音踏板", "调制"]
sources:
  - title: "Apple · Logic Pro · 钢琴卷帘编辑器中的自动化/MIDI 区域"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpa90a61bf/mac"
  - title: "Apple · Logic Pro · 控制更改事件"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp2158ecea/mac"
  - title: "Apple · Logic Pro · 过滤事件类型"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp21590343/mac"
---

# MIDI 控制器区域与事件列表数值

MIDI 控制更改包含通道、控制器编号与数值。同一数据可以显示为曲线，也可以逐事件查看。

1. 选择 MIDI 片段，按 **P**，在钢琴卷帘中点按“显示/隐藏自动化”。将自动化按钮设为“片段”，让控制器事件跟随音符。

2. 打开自动化/MIDI 参数菜单。连续曲线可选调制（CC 1），踏板变化选延音（CC 64）。用循环切换按钮浏览已有数据的区域。

3. 在该区域绘制或移动控制点。普通开关式延音踏板按下用 127，松开用 0。缺少松开事件可能使音符在片段结束后继续延音。

![延音与调制事件](./assets/diagram.svg)

4. 选 `窗口 > 打开事件列表`（**⌘7**）。显示片段内事件后，用事件类型按钮隐藏音符，保留控制更改事件。

5. 编辑位置改变时间，Ch 指定 1–16 通道，Num 指定控制器，Val 设定 0–127 的数值。改变 Num 会把信息转到另一控制器。
