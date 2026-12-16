---
name: kicad-schematic-pdf
title: "层次原理图交互式 PDF 绘制"
description: "输出带符号字段弹窗和图纸跳转链接的原理图文档。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["原理图编辑器", "绘制", "交互式 PDF", "图纸链接", "属性弹窗"]
sources:
  - title: "KiCad 9.0 · 原理图编辑器 · 绘图"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#plotting"
  - title: "KiCad 9.0 · 原理图编辑器 · 绘制选项"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#绘制选项"
  - title: "KiCad 9.0 · 原理图编辑器 · PDF 交互功能"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#interactive-pdf-features"
---

# 层次原理图交互式 PDF 绘制

在原理图编辑器选择**文件 → 绘制**，选择 **PDF**。指定输出目录及能容纳图框的页面尺寸。

- **绘制所有页**包含子图纸，为链接提供目标。单页独立出图可只绘制当前页。

- 启用**属性弹窗**可查看符号字段。分发文件前检查导出的字段内容。

![PDF 页面、子图纸、属性列表](./assets/controls.svg)

- **层次链接**从图纸符号和引脚跳到子图纸，从层次标签返回父图纸。这些对象上的链接优先于弹窗。

- **阅读器支持**程度各异。若弹窗无效，可在支持文档内导航的 PDF 阅读器中单独测试图纸链接。
