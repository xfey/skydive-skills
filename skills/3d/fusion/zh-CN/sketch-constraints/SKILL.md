---
name: fusion-sketch-constraints
title: "控制对齐、大小与连续性的几何约束"
description: "通过几何关系保持对齐、等长或连续，同时保留可独立编辑的尺寸。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["约束", "重合", "对称", "曲率"]
sources:
  - title: "Autodesk Fusion · 草图中的约束"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sketch/files/SKT-CONSTRAINTS.htm"
  - title: "Autodesk Fusion · 草图选项板参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sketch/files/GUID-4183A4B7-E002-4396-AD5A-7FF3C8B2F33A.htm"
  - title: "Autodesk Fusion · Fusion 键盘快捷键参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# 控制对齐、大小与连续性的几何约束

编辑草图时打开**草图 → 约束**。在**草图选项板**启用**显示约束**后可选中并删除单个约束。

- **重合**使端点相接或让点落在曲线上。**中点**使点居于线段正中，绘制时按住 **Shift** 可捕捉中点。**同心**只统一圆心，半径仍独立。

- **水平/垂直**沿草图坐标轴对齐。**平行**统一两线方向，**共线**还消除两线间距。**垂直**使两者成直角。

![约束保持的几何关系](./assets/controls.svg)

- **相等**关联长度或半径。使用**对称**时先选对象对，再选对称轴。**固定/取消固定**可锁定当前大小和位置或解除锁定。

- **相切**使接触处切向一致。**曲率**用于样条与另一曲线相接，还匹配接点曲率，达到 G2 连续。
