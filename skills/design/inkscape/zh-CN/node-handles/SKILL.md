---
name: inkscape-node-handles
title: "控制柄锁定与区段曲率"
description: "锁定柄长、约束方向或联动旋转两柄。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["节点工具", "控制柄长度", "角度约束", "贝塞尔"]
sources:
  - title: "Inkscape · 入门指南 · Editing Paths with the Node Tool"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/editing-paths.html"
  - title: "Inkscape · 1.4.2 源码 · node.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tool/node.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 控制柄锁定与区段曲率

锁定柄长、约束方向或联动旋转两柄。

1. 按 **N**，在控制栏显示贝塞尔控制柄。按 **Shift** 从节点拖出缩回的柄。按 **Control** 单击柄（**Ctrl+单击**）可将它收回。

2. **⌥ 拖动**（**Alt+拖动**）保持柄长。按 **Control**（**Ctrl**）约束角度。组合使用可定长分步旋转。

![控制柄锁定与区段曲率 · 固定长度 · 双柄旋转 · 曲线段](./assets/controls.svg)

3. 尖端节点两柄都伸出时，按 **Shift** 拖动一柄可让两柄转过相同角度，保持夹角。

4. 直接拖动区段使其弯曲。选中两端后按 **Shift+L** 转直线，按 **Shift+U** 恢复曲线柄。
