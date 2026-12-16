---
name: fusion-sketch-dimensions
title: "驱动尺寸与从动尺寸"
description: "约束长度或角度，读取随几何变化的尺寸并在其他表达式中引用。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["草图尺寸", "驱动", "从动"]
sources:
  - title: "Autodesk Fusion · 草图中的尺寸"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sketch/files/SKT-SKETCH-CREATE-DIMENSIONS.htm"
  - title: "Autodesk Fusion · 标注草图几何图元的尺寸"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sketch/files/SKT-CREATE-DIMENSIONS.htm"
  - title: "Autodesk Fusion · 尺寸标注中的表达式和参数"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sketch/files/GUID-715E7B9F-453B-4660-BC8B-E0C7B0E2ED80.htm"
  - title: "Autodesk Fusion · Fusion 键盘快捷键参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# 驱动尺寸与从动尺寸

在草图中按 **D** 调用**创建 → 草图尺寸**。选取几何图元，移动指针确定测量方向，单击放置尺寸。

- 选一条线段标长度，选两条不平行直线标角度，选两点标距离。将指针移到两点上方或侧方可切换水平和竖直距离。

- **驱动**尺寸根据数值或表达式求解几何形状。输入用户参数名，或在输入框激活时单击另一尺寸以引用其参数。

![尺寸依赖关系](./assets/controls.svg)

- 继续添加驱动尺寸会造成过约束时，使用**从动**尺寸。圆括号表示测量结果，例如 30 × 40 矩形的对角线长度。

- 右键单击尺寸选**切换从动**或**切换驱动**。改为驱动前先解除冲突约束。从动值只读，仍可供下游特征引用。
