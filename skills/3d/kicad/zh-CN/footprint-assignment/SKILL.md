---
name: kicad-footprint-assignment
title: "封装分配工具的筛选与等效文件"
description: "按封装规格、焊盘数及可复用的值映射匹配符号与库封装。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["原理图编辑器", "分配封装", "封装分配工具", "封装筛选规则", ".equ"]
sources:
  - title: "KiCad 9.0 · 原理图编辑器 · 封装分配工具概述"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#封装分配工具概述"
  - title: "KiCad 9.0 · 原理图编辑器 · 筛选 \"封装\" 列表"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#filtering-the-footprint-list"
  - title: "KiCad 9.0 · 原理图编辑器 · 使用封装分配工具自动分配封装"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#automatically-associating-footprints-to-components"
---

# 封装分配工具的筛选与等效文件

在原理图编辑器选择**工具 → 分配封装**。封装分配工具左侧为库，中间为符号，右侧为候选封装。

- **筛选**取所选库、符号封装筛选规则及引脚数的交集。列表为空时查看底部筛选条件，逐项放宽。

- 在**预览**中核对间距、焊盘编号和方向。对照引脚与焊盘编号，尤其留意中心裸露焊盘和不同封装变体。

![符号引脚、筛选条件、封装焊盘](./assets/controls.svg)

- **双击**候选项即可分配 `库名:封装名` 标识。多选符号时可统一分配同一封装。

- **自动分配封装**读取 `.equ` 文件中的值与封装映射。补齐空行后保存到原理图，再按 **F8**。
