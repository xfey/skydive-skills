---
name: inkscape-text-outlines
title: "文本串打散与文字转路径"
description: "在独立可编辑字符与不依赖字体的轮廓间选择。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["文本串打散为字符", "文字转路径", "对象转路径", "字腔"]
sources:
  - title: "Inkscape · 入门指南 · Editing Nodes on a Geometrical Shape"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/objects-to-paths.html"
  - title: "Inkscape · 1.4.2 源码 · menus.ui"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/ui/menus.ui"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 文本串打散与文字转路径

在独立可编辑字符与不依赖字体的轮廓间选择。

1. 用 **T** 完成排版并保留可编辑原稿。转换前解决字体缺失、字体替换和文本框溢出。

2. 需要逐字定位时，用**文字 → 文本串打散为字符**拆分字符串。拆分后不能再按连续段落编辑。

![文本串打散与文字转路径 · 文字串 · 独立字符 · 轮廓节点](./assets/controls.svg)

3. 要获得不依赖字体的曲线，选择文字后按 **⇧⌘C**（**Ctrl+Shift+C**）执行**路径 → 对象转路径**，字符变成路径几何。

4. 需要单独轮廓时用 **⇧⌘G**（**Ctrl+Shift+G**）解散群组。保留字腔的复合路径结构，使后续编辑不破坏孔洞。
