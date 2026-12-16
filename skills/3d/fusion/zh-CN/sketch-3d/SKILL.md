---
name: fusion-sketch-3d
title: "三维草图的平面、轴与路径约束"
description: "切换临时绘图平面，为扫掠与放样连接不共面的路径段。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["三维草图", "草图选项板", "操纵器"]
sources:
  - title: "Autodesk Fusion · Fusion 中的草图"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sketch/files/SKT-3D-SKETCH.htm"
  - title: "Autodesk Fusion · 三维草图工具参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sketch/files/SKT-REF-3D-SKETCH-SUPPORTED-CMD.htm"
  - title: "Autodesk Fusion · 三维草图约束参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sketch/files/SKT-REF-3D-SKETCH-SUPPORTED-CONSTRAINT.htm"
---

# 三维草图的平面、轴与路径约束

启动草图后启用**草图选项板 → 三维草图**，使后续的点可以离开初始平面。

- 启动**直线**（**L**）、**圆弧**或**样条曲线**并放置第一点。在三维草图操纵器上选取平面，将其作为过该点的临时绘图平面。

- 沿轴绘制正交线段。拖动旋转控制柄可使平面倾斜指定角度。点在当前视图中重合时可动态观察以分辨深度。

![三维草图操纵器](./assets/controls.svg)

- 共用端点施加**重合**约束，平滑过渡处施加**相切**约束。某一视图中的交点沿视线方向仍可能有间隙。

- 将相连的曲线链用作扫掠路径。在路径法平面上另建平面轮廓草图。关闭**三维草图**后，已有空间点仍留在原处。
