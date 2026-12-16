---
name: kicad-symbol-fields
title: "符号字段表与分组批量编辑"
description: "在表格中修改属性，控制每次编辑影响的符号范围。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["原理图编辑器", "符号字段表", "分组", "虚拟字段", "DNP"]
sources:
  - title: "KiCad 9.0 · 原理图编辑器 · 符号字段表"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#symbol-fields-table"
  - title: "KiCad 9.0 · 原理图编辑器 · 虚拟字段"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#symbol-fields-table-virtual-fields"
  - title: "KiCad 9.0 · 原理图编辑器 · 简化填写字段的技巧"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#简化填写字段的技巧"
---

# 符号字段表与分组批量编辑

在原理图编辑器打开**工具 → 编辑符号字段**。左侧面板控制**符号字段表**的列。

- **显示**控制可见字段。更改列标题会更改导出标题，底层字段名称保持不变。

- **分组**要求所有勾选的键都相同。按值和封装同时分组，可区分数值相同但封装不同的器件。

![字段、按键分组、展开分组](./assets/controls.svg)

- 编辑**分组行**会修改所有成员。只改一个器件时先展开行。粘贴矩形单元格区域可填写多个字段。

- `${DNP}` 等**虚拟字段**会显示属性复选框。将修改应用到原理图后，可按当前表格布局导出。
