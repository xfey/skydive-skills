---
name: inkscape-spray-instances
title: "喷绘副本、克隆与合并路径"
description: "控制散布实例与源对象及邻近对象的关系。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["喷绘工具", "副本", "克隆", "散布"]
sources:
  - title: "Inkscape · 入门指南 · Ways of Drawing in Inkscape"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/ways-drawing.html"
  - title: "Inkscape · 1.4.2 源码 · spray-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/spray-tool.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 喷绘副本、克隆与合并路径

控制散布实例与源对象及邻近对象的关系。

1. 选中源对象，启用**喷绘工具 (A)**。副本模式生成独立对象，克隆模式与原始几何保持链接。

2. 希望兼容的轮廓合并时选单一路径模式。合并后无法单独移动每个喷绘印记。

![喷绘副本、克隆与合并路径 · 随机副本 · 关联克隆 · 单一路径](./assets/controls.svg)

3. 用笔刷宽度控制覆盖范围，用数量参数控制密度。**散布**决定印记在距中心的目标距离附近分散的程度。

4. 分别设置旋转与缩放变化。需要分开印记时开启防重叠，并为边界框留出空间。
