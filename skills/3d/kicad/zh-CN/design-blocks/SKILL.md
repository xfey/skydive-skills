---
name: kicad-design-blocks
title: "原理图设计图块库与插入方式"
description: "在 KiCad 9 保存可复用选区，选择直接插入或作为图纸放置。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["原理图编辑器", "设计图块", "设计图块库", "作为图纸放置", "Shift+B"]
sources:
  - title: "KiCad 9.0 · 原理图编辑器 · 原理图设计图块"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#schematic-design-blocks"
  - title: "KiCad 9.0 · 原理图编辑器 · 在原理图中使用设计图块"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#using_design_blocks_in_a_schematic"
  - title: "KiCad 9.0 · 原理图编辑器 · 保存与管理设计图块"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#saving_and_managing_design_blocks"
---

# 原理图设计图块库与插入方式

在原理图编辑器打开**视图 → 面板 → 设计图块**。用**设置 → 管理设计图块库**登记库。

- 用**保存选区为设计图块**将所选符号与连接存入选定库。将接口标签一并选入以保留连接边界。

- **将当前图纸另存为设计图块**可保存整张图纸。9.0 设计图块不支持嵌套图纸。

![选区、图块库、作为图纸](./assets/controls.svg)

- 按 **Shift+B** 放置所选图块。关闭**作为图纸放置**时，复制的项目落在当前图纸上，局部标签共用其作用域。

- 启用**作为图纸放置**可添加子图纸。库中后续修改不会同步到已插入副本。**8.0** 可直接复用子原理图文件。
