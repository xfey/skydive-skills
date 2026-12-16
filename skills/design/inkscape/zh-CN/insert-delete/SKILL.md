---
name: inkscape-insert-delete
title: "插入节点与删除拟合"
description: "细分区段，或删除细节并控制相邻节点的重连方式。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["节点工具", "插入节点", "删除节点", "曲线拟合"]
sources:
  - title: "Inkscape · 入门指南 · Node Tool Options"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/node-operations.html"
  - title: "Inkscape · 1.4.2 源码 · multi-path-manipulator.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tool/multi-path-manipulator.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 插入节点与删除拟合

细分区段，或删除细节并控制相邻节点的重连方式。

1. 用 **N** 双击区段，在指针处增加节点并保留曲线形状。

2. 选中相邻节点，按 **Shift+I** 或 **Insert** 在每个选中区段中点插入节点。连同新节点再次操作可继续细分。

![插入节点与删除拟合 · 细分 · 曲线拟合 · 移除区段](./assets/controls.svg)

3. **Delete** 或**退格键**删除节点，通常会拟合剩余曲线。**Shift+Delete** 改变拟合方式，默认行为取决于保形首选项。

4. 用 **Control+Delete**（**Ctrl+Delete**）以直线重连。要留缺口，选中限定区段的两个节点，按 **⌥Delete**（**Alt+Delete**）。
