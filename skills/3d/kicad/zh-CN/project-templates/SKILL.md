---
name: kicad-project-templates
title: "工程模板、归档与版本升级"
description: "使用可复用配置新建工程，从 8.0 迁移到 9.0 时保留可重新打开的副本。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["工程管理器", "工程模板", "打包工程", ".kicad_pro", "独立模式"]
sources:
  - title: "KiCad 9.0 · 工程管理器 · 使用模板"
    url: "https://docs.kicad.org/9.0/zh/kicad/kicad.html#使用模板"
  - title: "KiCad 9.0 · 工程管理器 · 单机模式"
    url: "https://docs.kicad.org/9.0/zh/kicad/kicad.html#单机模式"
  - title: "KiCad 9.0 · 工程管理器 · 保存和加载工程档案"
    url: "https://docs.kicad.org/9.0/zh/kicad/kicad.html#project-archive"
  - title: "KiCad 9.0 · 工程管理器 · 从早期版本迁移文件"
    url: "https://docs.kicad.org/9.0/zh/kicad/kicad.html#从早期版本迁移文件"
---

# 工程模板、归档与版本升级

在工程管理器选择**文件 → 从模板新建工程**。选中模板，查看说明及自带的电路板轮廓后再创建工程。

- **模板文件**复制到新目录，后续修改与源模板相互独立。按 **⌘N**（Windows/Linux 为 **Ctrl+N**）可新建空白工程。

- **工程模式**从 `.kicad_pro` 开始。从这里启动两个编辑器才能联动交叉探测与正向批注。独立运行的编辑器缺少工程联动。

![模板文件、工程目录、ZIP 归档](./assets/controls.svg)

- **文件 → 打包工程**将支持的工程文件收集到 ZIP。位于工程目录之外的模型与自定义库需另行携带。

- **文件 → 解包工程**恢复到指定目录。用 9.0 保存前保留原始 8.0 副本，旧版编辑器通常无法读取新版文件格式。
