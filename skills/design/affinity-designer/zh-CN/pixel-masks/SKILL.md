---
name: affinity-designer-pixel-masks
title: "像素蒙版与可编辑矢量蒙版"
description: "选择连续灰度遮罩或节点控制的边界，并调整蒙版作用范围。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["像素蒙版", "矢量蒙版", "停用蒙版", "蒙版至下面"]
sources:
  - title: "Affinity Designer 2 · 图层蒙版"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Layers/LayerMasks.html"
  - title: "Affinity Designer 2 · 图层拖放区"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Layers/layerDropZones.html"
  - title: "Affinity Designer 2 · 键盘快捷方式"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Workspace/shortcuts.html"
---

# 像素蒙版与可编辑矢量蒙版

选择连续灰度遮罩或节点控制的边界，并调整蒙版作用范围。

1. 在**图层**面板选中目标，按 **⌥**（**Alt**）单击底部蒙版图标创建空蒙版。绘制前选中蒙版缩略图，**颜色**面板切换到灰阶。

2. 在**像素角色**用**绘图画笔工具 (B)** 绘制，白色显示，黑色隐藏，灰色部分显示。**擦除画笔工具 (E)** 可在蒙版上隐藏区域。

![像素蒙版与可编辑矢量蒙版 · 像素蒙版 · 矢量蒙版 · 停用蒙版](./assets/controls.svg)

3. 要用矢量蒙版，在目标上方放置填充曲线，右键选择**蒙版至下面**。回到 Designer 角色，用**节点工具 (A)** 选中蒙版曲线修改边缘。

4. 把蒙版拖出父级可作用于同级下方图层。拖到目标缩略图则只影响一个对象。按 **Shift** 单击折叠的蒙版缩略图，对照未遮罩结果。
