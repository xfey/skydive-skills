---
name: affinity-designer-transform-expressions
title: "变换表达式与缩放覆盖"
description: "从其他字段计算尺寸，并控制哪些属性随对象一起缩放。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["锚点", "分别变换", "缩放覆盖", "表达式"]
sources:
  - title: "Affinity Designer 2 · 变换面板"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Panels/transformPanel.html"
  - title: "Affinity Designer 2 · 变换对象"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/ObjectControl/transform.html"
  - title: "Affinity Designer 2 · 字段输入表达式"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/Workspace/expressions.html"
---

# 变换表达式与缩放覆盖

从其他字段计算尺寸，并控制哪些属性随对象一起缩放。

1. 选中对象并打开**窗口 > 变换**。输入 **X**、**Y**、**W** 或 **H** 前先选锚点。从中心缩放可让中心位置保持固定。

2. 解除宽高关联后可独立计算。在 **H** 输入 `w/2` 取宽度一半。在 **X** 输入 `+=20` 向右移动 20 个文档单位，在 **W** 输入 `*1.2` 增宽 20%。

![变换表达式与缩放覆盖 · 锚点 · 分别变换 · 缩放覆盖](./assets/controls.svg)

3. 多选后启用**移动工具 > 分别转换对象**。在 **W** 中输入 `=100px` 将每一项设为绝对宽度 100 px，保留开头的等号。

4. 启用**缩放覆盖**并打开下拉箭头。在调整大小前，分别将线宽、形状拐角、图层特效半径或文本框内容设为**随对象缩放**或**锁定**。
