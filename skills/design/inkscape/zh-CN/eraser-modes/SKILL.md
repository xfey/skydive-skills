---
name: inkscape-eraser-modes
title: "擦除工具的删除、切割与裁剪"
description: "选择整项移除、减去几何区域或隐藏局部。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["擦除工具", "删除", "切割", "裁剪"]
sources:
  - title: "Inkscape · 入门指南 · Ways of Drawing in Inkscape"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/ways-drawing.html"
  - title: "Inkscape · 1.4.2 源码 · eraser-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/eraser-tool.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 擦除工具的删除、切割与裁剪

选择整项移除、减去几何区域或隐藏局部。

1. 先选目标限定范围，再按 **Shift+E** 启用**擦除工具**。未选择时手势也可能影响其他可编辑对象。

2. 整对象删除模式下，只要触及就移除整个对象。笔刷宽度不决定剩余轮廓。

![擦除工具的删除、切割与裁剪 · 删除对象 · 切割几何 · 裁剪区域](./assets/controls.svg)

3. 切割模式减去笔刷扫过的区域。设置宽度并启用打散选项，可把切断的部分分开。

4. 对图像等内容可用裁剪模式可逆地隐藏局部。检查生成的裁剪后，用**对象 → 裁剪 → 释放裁剪**恢复隐藏内容。
