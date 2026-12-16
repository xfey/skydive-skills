---
name: sketchup-guides-resize
title: "卷尺辅助线与整体缩放"
description: "区分辅助定位与尺寸校准，控制已知距离影响的编辑范围。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["卷尺", "辅助线", "量角器", "调整大小"]
sources:
  - title: "SketchUp · Measuring Distance"
    url: "https://help.sketchup.com/zh-cn/measuring-distance"
  - title: "SketchUp · Using Guides"
    url: "https://help.sketchup.com/zh-cn/using-guides"
  - title: "SketchUp · 缩放模型或模型部分"
    url: "https://help.sketchup.com/zh-cn/sketchup/scaling-your-model-or-parts-your-model"
---

# 卷尺辅助线与整体缩放

**工具 → 卷尺**（`T`）在光标旁显示模式。点按 **⌥**（Windows **Ctrl**）切换，辨认辅助线、辅助点或纯测量图标。

- 要画平行辅助线，从边的中部起步，垂直移开并输入 `150mm`。要放辅助点，在辅助点模式从端点出发，指定方向与距离。

- **工具 → 量角器**可画斜辅助线。依次单击顶点和基线，转动射线，键入 `30` 确认。**视图 → 辅助线**控制显示，**编辑 → 删除辅助线**清除辅助线。

![平行辅助线  ·  150 mm · 2 m → 3 m  ·  1.5 倍](./assets/controls.svg)

- 校准整个模型时，退出所有群组。在测量模式依次单击已知边的两端。第二次单击后键入真实长度，如 `3m`，回车并确认调整模型大小。

- 所有受影响的长度都乘以**目标值 ÷ 实测值**。将读数 2 m 校正为 3 m，三个方向都放大到 1.5 倍。

- 只调整局部时先进入群组再测量。编辑组件定义会影响关联实例，若只改一个，先右键选**创建唯一**。
