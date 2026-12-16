---
name: logic-pro-piano-roll-brush
title: "笔刷样式、连奏修剪与音符力度"
description: "绘制重复 MIDI 音型，按后续音符修剪终点并保留力度差异。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["笔刷工具", "连奏", "力度", "钢琴卷帘"]
sources:
  - title: "Apple · Logic Pro · 添加音符"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpa904cb3a/mac"
  - title: "Apple · Logic Pro · 调整音符大小"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpa90a4474/mac"
  - title: "Apple · Logic Pro · 编辑音符力度"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpa8fee137/mac"
---

# 笔刷样式、连奏修剪与音符力度

笔刷间距跟随时间量化。修剪命令与力度工具可在保留节奏的同时改变奏法。

1. 按 **P** 打开 MIDI 片段。选“时间量化”时值，横向拖动笔刷。拖移时按一下 **⇧** 可保持同一音高。

2. 选择一组音符，用笔刷按住 Control 点按它们，选“定义笔刷样式”。在空白处拖移即可重复该音型。

3. 在“音阶量化”下勾选“吸附到音阶”，将铅笔和笔刷新建的音符限制在所选音阶内。

![重复音型与力度](./assets/diagram.svg)

4. 选中单一旋律线，在 `编辑 > 修剪` 中把音符终点修剪到后续音符。间隔 8 个嘀嗒使发音分开，重叠 4 个嘀嗒便于连奏衔接。

5. 用指针按住 **⌃⌘** 上下拖移调整力度。多个音符保持相对差值，直到有音符触及 1–127 的边界。
