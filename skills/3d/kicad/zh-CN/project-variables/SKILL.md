---
name: kicad-project-variables
title: "工程文本变量与字段替换"
description: "在原理图与电路板文本中复用版本信息和实时字段值。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["原理图编辑器", "文本变量", "字段替换", "PROJECTNAME", "原理图配置"]
sources:
  - title: "KiCad 9.0 · 原理图编辑器 · 文本变量"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#schematic-setup-text-variables"
  - title: "KiCad 9.0 · PCB 编辑器 · 文本变量"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#board-setup-text-variables"
  - title: "KiCad 9.0 · 原理图编辑器 · 文本变量"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#text-variables"
---

# 工程文本变量与字段替换

打开**文件 → 原理图配置 → 文本变量**或**文件 → 电路板配置 → 文本变量**。两个编辑器共用工程级变量定义。

- **添加**名称如 `REVISION_ID` 和替换字符串。定义中只填名称，不加定界符。

- 在原理图编辑器按 **T** 添加文本，输入 `${REVISION_ID}` 显示已存字符串。电路板文本可使用相同表达式。

![变量定义、共用值、两份图纸](./assets/controls.svg)

- `${PROJECTNAME}` 等**内置变量**从当前工程取值。原理图文本可用 `${R1:VALUE}` 按位号引用符号字段。

- **修改定义**会更新所有引用文本。库路径由独立的路径配置窗口管理，更改文本替换值不会迁移库。
