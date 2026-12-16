---
name: sketchup-layout-scaled-drawing
title: "LayOut 按比例绘图群组"
description: "用实际尺寸绘制原生二维图形，控制其在图纸上的占用范围。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["LayOut", "按比例绘图", "绘图模式", "图纸空间"]
sources:
  - title: "LayOut · Creating a Scaled Drawing"
    url: "https://help.sketchup.com/zh-cn/layout/creating-scaled-drawing"
  - title: "LayOut · Document Setup"
    url: "https://help.sketchup.com/zh-cn/layout/document-setup"
  - title: "LayOut · Perspective and Scale"
    url: "https://help.sketchup.com/zh-cn/layout/perspective-and-scale"
---

# LayOut 按比例绘图群组

在 LayOut 中打开**窗口 → 按比例绘图**。设置绘图比例，或先选一个正交 SketchUp 视口以沿用其比例。

- 支持无纸画布时选**进入绘图模式**（Enter Draw Mode）。早期版本用**创建比例绘图**。在测量框按实际尺寸输入线段和图形大小。

- 1:20 时，`2m` 线段在纸上占 100 mm。1:50 时同一线段占 40 mm。显示比例改变纸上长度，所代表的实际距离保持不变。

![1:20  ·  2 m 对应 100 mm · 1:50  ·  2 m 对应 40 mm](./assets/controls.svg)

- 用**隐藏**或**淡化**控制周边内容的可见程度。点**退出绘图模式**或按 **Esc**，几何体以比例群组形式回到页面。

- 已有 LayOut 线稿成组后右键**比例**，选所需比值。选中比例群组并用**编辑绘图**，可在同一比例下继续添加实体。

- 普通图纸文字和边框留在比例群组外。描绘视口内容时，先将视口锁在单独图层上。SketchUp 视口的机位与比例由**SketchUp 模型**面板单独控制。
