---
name: sketchup-edge-styles
title: "轮廓线、后边线与景深线宽"
description: "单独控制遮挡线、外轮廓与端点显示，保留实际边线位置。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["边线设置", "轮廓线", "后边线", "景深提示", "端点"]
sources:
  - title: "SketchUp · Edge Styles"
    url: "https://help.sketchup.com/zh-cn/sketchup/edge-styles"
  - title: "SketchUp · Creating and Editing a Style"
    url: "https://help.sketchup.com/zh-cn/sketchup/creating-and-editing-style"
  - title: "SketchUp · 默认键盘快捷键"
    url: "https://help.sketchup.com/zh-cn/default-keyboard-shortcuts"
---

# 轮廓线、后边线与景深线宽

**窗口 → 样式**（Windows **窗口 → 默认面板 → 样式**）进入**编辑 → 边线设置**。勾选**边线**显示模型普通边界。

- **轮廓线**按像素加粗剪影与外边界。可从 2 像素开始与内部分线区分。随相机移动，构成剪影的边也会变化。

- **后边线**（`K`）以虚线显示被挡住的边，同时关闭 **X 射线**（X 光透视）。要得到没有内部参考线的实体外观，再按一次关闭。

![轮廓线  ·  剪影 · K  ·  遮挡边为虚线](./assets/controls.svg)

- **景深提示**使近处线条更粗，输入前景线宽即可。**端点**加粗各段末端，分段圆周上可能出现密集黑点。

- **延长线**让笔画超出端点，捕捉位置不变。**抖动**叠加错位笔画。要让线条交点与实际交点吻合，可关闭两项。

- 选**颜色 → 按轴**排查偏离坐标轴的边，再切回**全部相同**。点**用更改更新样式**保存设置。
