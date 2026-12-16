---
name: inkscape-select-same
title: "选取相同对象与属性搜索"
description: "按样本外观扩展选择，或按指定对象属性查找。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["选取相同对象", "填充颜色", "描边线型", "查找/替换"]
sources:
  - title: "Inkscape · 入门指南 · The Selector Tool"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/selector-tool.html"
  - title: "Inkscape · 1.4.2 源码 · find.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/find.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 选取相同对象与属性搜索

按样本外观扩展选择，或按指定对象属性查找。

1. 选择一个参照对象，在**编辑 → 选取相同对象**中选**填充颜色**或**描边颜色**，按单一通道匹配。

2. 用**描边线型**匹配线条属性，用**填充与描边**组合匹配。**对象类型**（**⇧⌥A**，**Shift+Alt+A**）可跨颜色选取同类对象。

![选取相同对象与属性搜索 · 填充颜色 · 描边线型 · 按 ID 查找](./assets/controls.svg)

3. 查找标签、ID 或文字时，按 **⌘F**（**Ctrl+F**）打开**编辑 → 查找/替换**，先限定搜索范围与对象类型。

4. 选择文字内容或属性作为检索目标。显示标签和 XML ID 可能不同，替换前可先选中匹配项。
