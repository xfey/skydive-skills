---
name: inkscape-object-properties
title: "对象 ID、标签与描述"
description: "分别设置 SVG 引用标识、图层导航名称与描述信息。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["对象属性", "ID", "标签", "标题", "描述"]
sources:
  - title: "Inkscape · 入门指南 · The User Interface"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/interface.html"
  - title: "Inkscape · 1.4.2 源码 · object-properties.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/object-properties.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 对象 ID、标签与描述

分别设置 SVG 引用标识、图层导航名称与描述信息。

1. 选择单个对象，打开**对象 → 对象属性**（**⇧⌘O**，**Ctrl+Shift+O**）。ID 与标签各有用途。

2. 输入唯一 **ID** 供引用。以字母开头且不含空格的短标识便于在 CSS 中使用。已有 ID 不能重复使用。

![对象 ID、标签与描述 · SVG 标识 · 对象标签 · 描述](./assets/controls.svg)

3. 用**标签**设置图层与对象中的显示名称。标签可含空格，也可能用于批量导出的文件名。

4. 输入**标题**与**描述**保存 SVG 说明信息。单击**设置**提交。这些字段不会创建可见文字对象。
