---
name: inkscape-node-transform
title: "节点变换与对齐"
description: "缩放或对齐部分节点，同时固定路径其余部分。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["节点工具", "变形控制手柄", "对齐节点", "分布节点"]
sources:
  - title: "Inkscape · 入门指南 · Node Tool Options"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/node-operations.html"
  - title: "Inkscape · 1.4.2 源码 · node-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/node-tool.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 节点变换与对齐

缩放或对齐部分节点，同时固定路径其余部分。

1. 按 **N** 选择路径，框选所需节点。用 **Shift 单击** 增减单个节点。

2. 在工具栏显示选中节点的变形控制手柄。拖角缩放节点组，范围外与之相连的区段随之伸缩。

![节点变换与对齐 · 节点选择 · 变换节点组 · 对齐节点](./assets/controls.svg)

3. 再次单击已选节点切换到旋转与错切控制柄。先放置旋转中心，再拖动旋转柄。

4. 保持节点工具激活，打开**对象 → 对齐与分布**（**⇧⌘A**，**Ctrl+Shift+A**），将节点对齐到同一直线或按横纵坐标分布。
