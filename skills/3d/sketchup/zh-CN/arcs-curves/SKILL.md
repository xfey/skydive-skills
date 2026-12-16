---
name: sketchup-arcs-curves
title: "圆弧、圆与可编辑曲线"
description: "按控制点选择画弧方式，保留半径与分段的编辑能力。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["两点圆弧", "圆形", "焊接边线", "炸开曲线"]
sources:
  - title: "SketchUp · 绘制基本形状"
    url: "https://help.sketchup.com/zh-cn/sketchup/drawing-basic-shapes"
  - title: "SketchUp · Drawing Arcs"
    url: "https://help.sketchup.com/zh-cn/sketchup/drawing-arcs"
  - title: "SketchUp · Dividing, Splitting, and Exploding Lines and Faces"
    url: "https://help.sketchup.com/zh-cn/sketchup/dividing-splitting-and-exploding-lines-and-faces"
  - title: "SketchUp · 速查卡"
    url: "https://help.sketchup.com/zh-cn/quick-reference-cards"
---

# 圆弧、圆与可编辑曲线

**绘制 → 圆弧 → 两点圆弧**（`A`）从端点起笔。第二次单击确定弦长，拉出弓高后单击或键入高度。毫米模型中，弦长不超过 100 mm 时可输入 `50r` 指定 50 mm 半径。

- 从边线延伸时看**与边相切**提示。在相邻边间利用洋红色相切提示定位圆角。半圆推导对应弓高等于弦长的一半。

- **圆弧**先定圆心，再定半径与扫过角度。**扇形**保留两条半径边形成封闭区域。**三点圆弧**经过指定的中间点。

![两点圆弧  ·  弓高 · 扇形  ·  圆心与圆心角](./assets/controls.svg)

- **圆形**（`C`）由圆心和半径定义。落圆心前输入边数，或完成后立即输入 `48s`。边数翻倍也会使拉伸侧面的面片数翻倍。

- 选中完整曲线的边界，打开**实体信息**，在可编辑时修改**半径**或**段数**。相交切断曲线后可能失去这些控件。

- 右键**炸开曲线**可拆为独立边线。**焊接边线**将连续边合成可整体选择的普通曲线，原来的圆弧半径参数不会恢复。
