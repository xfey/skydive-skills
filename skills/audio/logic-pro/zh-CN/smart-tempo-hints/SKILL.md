---
name: logic-pro-smart-tempo-hints
title: "智能速度编辑器中的提示与强拍校正"
description: "用强拍、节拍和拍号提示修正小节错位或速度误判。"
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: zh-CN
os: [macos]
tags: ["智能速度编辑器", "提示模式", "强拍"]
sources:
  - title: "Apple · Logic Pro · 使用提示改进速度分析"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcpb99c36d7/mac"
  - title: "Apple · Logic Pro · 使用节拍标记修正速度分析结果"
    url: "https://support.apple.com/zh-cn/guide/logicpro/lgcp644481aa/mac"
---

# 智能速度编辑器中的提示与强拍校正

提示为重新分析提供依据，节拍标记则显示分析得到的源文件时序。

1. 选择音频片段，按 **E** 后点按“智能速度”。启动试听，按 **M** 开启编辑器节拍器。

2. 启用“提示模式”。在波形上部连续点按各小节起点来标出强拍。弱起音符留在第一个提示之前。

3. 分析结果成了半速或倍速时，点按下部补充中间拍。试听时可按 **D** 标强拍、按 **T** 标节拍。

![波形上的时序提示](./assets/diagram.svg)

4. 点按强拍提示上方的拍号指示来指定拍号。把错位提示拖到起音处，或连按将其删除。

5. 如果关闭了 `编辑 > 自动应用更改`，点按橙色“应用更改”重新计算。关闭提示模式可直接编辑节拍标记。这些编辑描述文件时序，与 LCD 项目速度分开。
