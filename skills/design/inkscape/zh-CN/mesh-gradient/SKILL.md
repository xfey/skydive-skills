---
name: inkscape-mesh-gradient
title: "网格渐变片区与角点颜色"
description: "用曲线网格控制局部颜色过渡。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["网格渐变工具", "网格渐变", "孔斯曲面", "双立方"]
sources:
  - title: "Inkscape · 入门指南 · Creating a Mesh Gradient"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/creating-a-mesh-gradient.html"
  - title: "Inkscape · 1.4.2 源码 · mesh-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/mesh-tool.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 网格渐变片区与角点颜色

用曲线网格控制局部颜色过渡。

1. 选中图形，在工具箱选**网格渐变工具**。选择填充或描边、矩形或锥形网格以及初始行列数。

2. 在对象上创建网格。选角节点并单击调色板色块。相邻片区共用角点颜色。

![网格渐变片区与角点颜色 · 角点颜色 · 曲线边界 · 网格细分](./assets/controls.svg)

3. 移动节点重新分布颜色。拖边控制柄弯曲片区边界。需要局部细化时双击边缘进行细分。

4. 比较**孔斯曲面**与**双立方**在片区间的平滑效果。查看器不支持网格时，可在可编辑 SVG 之外导出 PNG 渲染结果。
