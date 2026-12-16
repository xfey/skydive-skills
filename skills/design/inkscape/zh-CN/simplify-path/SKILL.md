---
name: inkscape-simplify-path
title: "简化阈值与实时拟合"
description: "减少密集节点并控制轮廓偏差。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["简化", "简化阈值", "减少节点", "LPE"]
sources:
  - title: "Inkscape · 入门指南 · Editing Paths with the Node Tool"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/editing-paths.html"
  - title: "Inkscape · 1.4.2 源码 · lpe-simplify.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-simplify.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 简化阈值与实时拟合

减少密集节点并控制轮廓偏差。

1. 选择路径，执行**路径 → 简化**（**⌘L**，**Ctrl+L**）。命令以更少节点拟合轮廓，可能使尖角变圆。

2. 快速重复会增强简化力度。两次操作间稍作停顿可恢复基础阈值，过度简化可撤销。

![简化阈值与实时拟合 · 密集输入 · 减少节点 · 拟合曲线](./assets/controls.svg)

3. 在**首选项 → 行为**中调整简化阈值。较小值可保留更多局部细节。

4. 需要随时调节时，在**路径 → 路径效果**中添加**简化**。调整效果阈值并切换可见性，与保留的原路径比较。
