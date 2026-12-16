---
name: kicad-wires-junctions
title: "连线走向、分支与结点"
description: "区分已连接的分支与交叉线，调整走向并保留端点连接。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["原理图编辑器", "连线", "结点", "连线走向", "W"]
sources:
  - title: "KiCad 9.0 · 原理图编辑器 · 绘制和编辑导线"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#drawing-and-editing-wires"
  - title: "KiCad 9.0 · 原理图编辑器 · 导线结点"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#wire-junctions"
  - title: "KiCad 9.0 · 原理图编辑器 · 移动符号"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#moving-symbols"
---

# 连线走向、分支与结点

在原理图编辑器将光标移到引脚或连线上，按 **W** 开始连线（**放置 → 拖动连线**）。单击固定拐点，在目标引脚处结束。

- 在受限转角模式下按 **/** 切换先走哪一段。双击留下自由端，按 **Esc** 取消尚未固定的预览段。

- 新连线终止在已有连线上时，**T 形分支**自动生成结点。没有结点的十字交叉保持两个网络独立。

![交叉不连接、分支自动连接、交叉处添加结点](./assets/controls.svg)

- 在交叉处按 **J** 放置结点。将光标指向任一连线，按反引号键高亮连接后的网络。

- 按 **G** 拖动线段可带动相邻段，**M** 仅移动选区。用 **I** 绘制的图形线条不传递信号。
