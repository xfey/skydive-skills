---
name: inkscape-xml-editor
title: "XML 编辑器节点与引用"
description: "查看 SVG 元素树，区分标签、ID 和被引用的定义。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["XML 编辑器", "属性", "ID", "defs"]
sources:
  - title: "Inkscape · 入门指南 · The User Interface"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/interface.html"
  - title: "Inkscape · 1.4.2 源码 · xml-tree.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/xml-tree.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# XML 编辑器节点与引用

查看 SVG 元素树，区分标签、ID 和被引用的定义。

1. 选中对象后按 **⇧⌘X**（**Ctrl+Shift+X**）打开**编辑 → XML 编辑器**。展开父级检查同级顺序与所选元素属性。

2. **id** 必须唯一，**inkscape:label** 是显示名称。只修改标签可保留基于 ID 的引用。

![XML 编辑器节点与引用 · 元素树 · 唯一 ID · 共用引用](./assets/controls.svg)

3. 从 **url(#g1)** 等颜料值追踪到 **defs** 中相应定义。编辑定义会改变所有引用它的对象，重命名 ID 前先检查引用。

4. 编辑属性值后在编辑器中确认。拖动节点重新排序。将元素移到不同群组可能改变继承样式与变换。
