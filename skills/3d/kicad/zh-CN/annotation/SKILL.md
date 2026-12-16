---
name: kicad-annotation
title: "位号批注范围与编号顺序"
description: "为符号分配唯一位号并保留已有电路板位号。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["原理图编辑器", "批注原理图", "位号", "自动批注", "编号"]
sources:
  - title: "KiCad 9.0 · 原理图编辑器 · 位号和符号批注"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#reference-designators-and-symbol-annotation"
  - title: "KiCad 9.0 · 原理图编辑器 · 自动批注"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#自动批注"
  - title: "KiCad 9.0 · 原理图编辑器 · 批注工具"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#annotation-tool"
---

# 位号批注范围与编号顺序

在原理图编辑器打开**工具 → 批注原理图**。`R?` 中的问号表示位号尚未分配。

- **范围**可限定为选区、当前图纸或整张原理图。包含子图纸时还会处理下级图纸。

- **保留已有批注**只补缺号。重置已有位号则可重新编号，包括已在 PCB 上布局的器件。

![待批注、先 X 后 Y、唯一位号](./assets/controls.svg)

- 按 X 或 Y 坐标指定**顺序**。用左侧工具栏切换新放置符号的自动批注。起始编号可按图纸预留号段，如第 3 页使用 ×100 偏移后从 301 开始。

- 单击**批注**执行。同一封装的单元共用编号，以后缀区分。按 **F8** 通过唯一标识同步位号变化。
