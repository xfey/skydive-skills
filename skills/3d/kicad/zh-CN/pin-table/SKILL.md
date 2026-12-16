---
name: kicad-pin-table
title: "引脚属性表分组与复用功能"
description: "批量编辑引脚类型和名称，同时保留封装编号。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["符号编辑器", "引脚属性表", "电气类型", "引脚复用", "符号检查器"]
sources:
  - title: "KiCad 9.0 · 原理图编辑器 · 引脚表"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#pin-table"
  - title: "KiCad 9.0 · 原理图编辑器 · 引脚属性"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#引脚属性"
  - title: "KiCad 9.0 · 原理图编辑器 · 定义引脚复用功能"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#alternate-pin-definitions"
---

# 引脚属性表分组与复用功能

在符号编辑器按 **P** 绘制引脚，单击顶部工具栏的**引脚属性表**。右键单击列标题可显示隐藏属性。

- **编号**对应封装焊盘，**名称**描述信号。即使图形样式相同，ERC 仍按电气类型检查。

- 使用**按名称分组**可统一编辑公共属性。若只修改部分引脚，选中对应行再分组。按单元筛选可缩小范围。

![引脚端点、引脚属性表、共用属性](./assets/controls.svg)

- 在引脚属性中为同一编号定义多个**复用功能**，分别设置名称、类型和样式。在原理图符号属性中选择实际功能。

- **符号检查器**可识别重复编号和偏离栅格的引脚。将连接端放到 50 mil 栅格上便于连线捕捉。
