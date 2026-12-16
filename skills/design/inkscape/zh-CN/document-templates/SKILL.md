---
name: inkscape-document-templates
title: "文档模板与默认设置"
description: "在新文档中复用页面规格、网格、参考线与命名图层。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["保存为模板", "默认模板", "由模板新建", "页面设置"]
sources:
  - title: "Inkscape · 入门指南 · Saving Your Work"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/saving.html"
  - title: "Inkscape · 1.4.2 源码 · save-template-dialog.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/save-template-dialog.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 文档模板与默认设置

在新文档中复用页面规格、网格、参考线与命名图层。

1. 在文档中准备可复用结构。用**文件 → 文档属性**（**⇧⌘D**，**Ctrl+Shift+D**）设置单位和网格。移除不应在所有新文件中出现的内容。

2. 选择**文件 → 保存为模板**。填写名称，可附加描述、作者和关键词以便识别模板。

![文档模板与默认设置 · 页面设置 · 图层结构 · 新文档](./assets/controls.svg)

3. 若要让 **⌘N**（**Ctrl+N**）使用此文档，勾选**设为默认模板**。其他模板仍可手动选择。

4. 用**文件 → 由模板新建**（**⌥⌘N**，**Ctrl+Alt+N**）从指定模板开始。保存新文档的更改不影响原模板。
