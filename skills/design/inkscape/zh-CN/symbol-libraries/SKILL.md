---
name: inkscape-symbol-libraries
title: "符号库与实例"
description: "查找库符号，将本地图形转为可复用的 SVG 定义。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["符号", "符号集", "当前文档", "实例"]
sources:
  - title: "Inkscape · 入门指南 · Cloning Objects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/cloning-objects.html"
  - title: "Inkscape · 1.4.2 源码 · symbols.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/symbols.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 符号库与实例

查找库符号，将本地图形转为可复用的 SVG 定义。

1. 按 **⇧⌘Y**（**Ctrl+Shift+Y**）打开**对象 → 符号**。选择一个符号集，或跨**所有符号集**搜索。

2. 把结果拖到画布。文档保存定义并放置引用。多次使用同一符号时位置与尺寸可以独立设置。

![符号库与实例 · 符号集 · 共用定义 · 实例尺寸](./assets/controls.svg)

3. 创建本地符号时选中图形，选择**当前文档**，用添加按钮建立定义。多个部件构成一个单元时先组成群组。

4. 只需编辑一个已放置实例时，按 **⇧⌥D**（**Shift+Alt+D**）断开链接。在 XML 编辑器修改共用定义会影响其余引用。
