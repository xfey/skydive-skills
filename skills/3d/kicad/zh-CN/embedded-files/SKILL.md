---
name: kicad-embedded-files
title: "嵌入字体、文档与模型"
description: "在 KiCad 9 中选择存放外部资源副本的设计文件。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["原理图编辑器", "嵌入文件", "嵌入字体", "kicad-embed", "3D 模型"]
sources:
  - title: "KiCad 9.0 · 原理图编辑器 · 嵌入文件"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#sch-embedding-files"
  - title: "KiCad 9.0 · PCB 编辑器 · 嵌入文件"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#pcb-embedding-files"
  - title: "KiCad 9.0 · PCB 编辑器 · 在封装中嵌入文件"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#fp-embedding-files"
---

# 嵌入字体、文档与模型

在**文件 → 原理图配置**或**文件 → 电路板配置**打开**嵌入文件**。添加文件可将内容保存在当前文档内。

- **嵌入引用**以 `kicad-embed://` 开头。将生成的引用复制到同一文档内支持的模型、数据手册或图框字段。

- **封装或符号级**资源仅供该库项目使用。若板上多个封装都要引用同一模型，可将其嵌入电路板。

![外部文件、嵌入副本、本地引用](./assets/controls.svg)

- **嵌入字体**让未安装对应字体的系统也能编辑文本。已存模型是副本，外部文件变化后需替换副本。

- **KiCad 8** 使用外部依赖。可用 `${KIPRJMOD}/models` 等相对工程路径集中存放。
