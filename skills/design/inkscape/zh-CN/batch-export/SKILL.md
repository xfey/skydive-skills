---
name: inkscape-batch-export
title: "批量导出目标与文件命名"
description: "将对象、图层或页面分别按多种格式与分辨率导出。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["批量导出", "图层", "页面", "后缀"]
sources:
  - title: "Inkscape · 入门指南 · Exporting a PNG File"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/export-png.html"
  - title: "Inkscape · 1.4.2 源码 · export-batch.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/export-batch.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 批量导出目标与文件命名

将对象、图层或页面分别按多种格式与分辨率导出。

1. 打开**文件 → 导出 → 批量导出**（**⇧⌘E**，**Ctrl+Shift+E**）。选择选中对象、图层或页面作为批量来源。

2. 勾选目标缩略图。给对象和页面设置便于识别的标签，因为它们参与文件命名。取消不需要的项。

![批量导出目标与文件命名 · 目标页面 · 格式行 · 独立文件](./assets/controls.svg)

3. 每种格式或比例添加一行，位图格式按需设置 DPI。为各版本添加不同后缀，避免分辨率不同却同名。

4. 选择目录和前缀，检查是否覆盖已有文件。勾选 n 项并设置 m 个输出行时，最多生成 **n × m** 个文件。
