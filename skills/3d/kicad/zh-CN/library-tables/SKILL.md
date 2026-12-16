---
name: kicad-library-tables
title: "全局库表与工程专用库表"
description: "解析库名称，通过相对路径在不同工作站之间迁移工程。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["原理图编辑器", "全局库", "工程专用库", "sym-lib-table", "fp-lib-table"]
sources:
  - title: "KiCad 9.0 · 原理图编辑器 · 管理表格条目"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#管理表格条目"
  - title: "KiCad 9.0 · PCB 编辑器 · 管理表的条目"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#管理表的条目"
  - title: "KiCad 9.0 · 工程管理器 · KiCad 路径变量"
    url: "https://docs.kicad.org/9.0/zh/kicad/kicad.html#kicad-environment-variables"
---

# 全局库表与工程专用库表

在**设置**中选择**管理符号库**或**管理封装库**。两个编辑器分别使用 `sym-lib-table` 和 `fp-lib-table` 文件。

- **全局库**供当前 KiCad 配置下的所有工程使用。**工程专用库**仅用于当前工程，名称相同时优先解析工程库。

- **将现有库添加到表中**时，符号选择 `.kicad_sym` 文件，封装选择含有各个 `.kicad_mod` 文件的 `.pretty` 目录。

![全局库、工程库、按库名解析](./assets/controls.svg)

- 库表中的**名称**对应 `库名:项目名` 中冒号前的部分。迁移库时可只修改路径，保持标识不变。

- **${KIPRJMOD}** 代表工程目录。将库表和库一起复制，`${KIPRJMOD}/lib/Local.pretty` 等路径即可随工程迁移。
