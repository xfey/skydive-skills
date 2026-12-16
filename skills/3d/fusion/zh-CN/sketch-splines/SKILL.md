---
name: fusion-sketch-splines
title: "拟合点样条曲线与控制点样条曲线"
description: "让样条经过指定点或用控制多边形调整形状，并通过曲率梳检查变化。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["拟合点样条曲线", "控制点样条曲线", "曲率控制柄"]
sources:
  - title: "Autodesk Fusion · 草图中的样条曲线"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sketch/files/SKT-SKETCH-CREATE-SPLINES.htm"
  - title: "Autodesk Fusion · 在草图中创建样条曲线"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sketch/files/SKT-CREATE-SPLINES.htm"
  - title: "Autodesk Fusion · 样条曲线阶数控制参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sketch/files/SKT-REF-SPLINE-DEGREE-CONTROL.htm"
---

# 拟合点样条曲线与控制点样条曲线

在**草图 → 创建 → 样条曲线**中，根据中间点是否必须落在成品曲线上选择类型。

- **拟合点样条曲线**经过每个单击位置。点对勾结束，选择拟合点，转动切线控制柄调整局部方向。

- 右键单击控制柄，选**激活曲率控制柄**。拖动端点改变局部弯曲程度。过多拟合点会增加必经位置，容易产生波动。

![点如何控制样条形状](./assets/controls.svg)

- **控制点样条曲线**随控制多边形变化。移动内部顶点可改变一段曲线。**样条曲线阶数**可选 3 阶或 5 阶。普通开放样条的首尾控制边决定端部切向。

- 右键单击样条选**切换曲率显示**。在**设置曲率显示**中修改曲率梳的**密度**和**比例**不会改变曲线。
