---
name: inkscape-extension-gallery
title: "扩展效果库与重复设置"
description: "查找已安装的扩展，并沿用或修改上次参数。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["扩展效果库", "实时预览", "上一个扩展", "先前的扩展设置"]
sources:
  - title: "Inkscape · 入门指南 · Extensions"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/extensions.html"
  - title: "Inkscape · 1.4.2 源码 · extensions-gallery.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/extensions-gallery.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 扩展效果库与重复设置

查找已安装的扩展，并沿用或修改上次参数。

1. 打开**扩展 → 扩展效果库**。按类别筛选或按名称搜索。库中列出可用效果和说明。

2. 在画布选择扩展需要的对象类型，然后点**运行**。省略号表明该效果可接受额外输入。

![扩展效果库与重复设置 · 查找效果 · 效果库 · 再次运行](./assets/controls.svg)

3. 若提供**实时预览**，参数改变时会重绘结果。点一次应用提交。常见几何扩展会直接把对象写入文档。

4. 按 **⌥Q**（**Alt+Q**）用相同设置运行**上一个扩展**。按 **⇧⌥Q**（**Shift+Alt+Q**）打开**先前的扩展设置**重新调整参数。
