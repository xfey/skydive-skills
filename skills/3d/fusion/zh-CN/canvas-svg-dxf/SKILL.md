---
name: fusion-canvas-svg-dxf
title: "画布校准与 SVG、DXF 插入"
description: "按已知距离缩放图像，或将矢量路径与 DXF 图层导入草图。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["画布", "校准", "插入 SVG", "插入 DXF"]
sources:
  - title: "Autodesk Fusion · 插入画布（图像）"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-INSERT-CANVAS.htm"
  - title: "Autodesk Fusion · 校准画布（图像）"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-SCALE-CANVAS.htm"
  - title: "Autodesk Fusion · 添加 SVG 图像"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-INS-SVG.htm"
  - title: "Autodesk Fusion · 插入 DXF 文件"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Model/files/SLD-INS-DXF.htm"
---

# 画布校准与 SVG、DXF 插入

**设计 → 插入**可放置图像参照或可编辑的草图几何图元。选取平面或平整面定位输入内容。

- **画布**放置位图参照。打开**穿透显示**可透过实体描图。关闭**可选择**可避免绘制草图时误选图像。

- 在浏览器展开**画布**，右键单击图像选**校准**。点选图上两点，输入实际距离。缩放倍数等于实际距离除以当前距离。

![比例与图层处理](./assets/controls.svg)

- **插入 SVG**将曲线放入草图。用控制点框或**比例**、X/Y 距离和 Z 角度对齐。填色图形要用于实体拉伸，路径仍须闭合。

- **插入 DXF**按**单位**解释坐标。筛选 **DXF 图层**，选**单个草图**可共用轮廓，选**每个图层一个草图**可分别控制可见性。
