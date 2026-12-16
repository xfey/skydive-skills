---
name: fusion-sweep-guides
title: "扫掠路径、引导轨道与引导曲面"
description: "控制截面沿空间路径移动的距离、旋转与缩放。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["扫掠", "引导轨道", "引导曲面"]
sources:
  - title: "Autodesk Fusion · 扫掠实体"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-SWEEP-SOLID.htm"
  - title: "Autodesk Fusion · 扫掠参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-REF-SWEEP.htm"
---

# 扫掠路径、引导轨道与引导曲面

打开**设计 → 实体 → 创建 → 扫掠**。在路径起点的法平面画轮廓可得到正截面。

- **单路径**沿一条曲线或曲线链扫掠。**垂直**使截面随路径转向，**平行**保持初始朝向。

- **距离**是 0 到 1 的路径比例，0.75 表示走完全长的四分之三。**扭曲角度**使截面沿途旋转，**锥度角**改变截面大小。

![截面的引导方式](./assets/controls.svg)

- **路径 + 引导轨道**使用第二条曲线。**缩放**随轨道间距改变两个方向的尺寸，**拉伸**只改一个方向，**无**只利用轨道控制朝向。

- **路径 + 引导曲面**用面引导朝向。若弯道内侧自交，可缩小轮廓宽度或增大局部弯曲半径。
