---
name: fusion-mesh-section
title: "网格截面草图与曲线拟合"
description: "提取网格平面截线，沿折线重建可选的草图曲线。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["网格截面", "将曲线拟合到网格截面", "草图"]
sources:
  - title: "Autodesk Fusion · 创建网格截面草图"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Mesh/files/MESH-CREATE-MESH-SECTION-SKETCH.htm"
  - title: "Autodesk Fusion · 将曲线拟合到网格截面"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Sketch/files/SKT-SKETCH-CREATE-FIT-CURVE-MESH-SECTION.htm"
---

# 网格截面草图与曲线拟合

用**网格 → 创建 → 创建网格截面草图**提取横截面，无须转换整个网格。

- 选择网格实体与**截面平面**。调节**距离**和**角度**直到出现橙色交线。用**数值输入**精确指定截面位置。

- 编辑生成的草图。网格截线用作参照。打开**草图 → 创建 → 将曲线拟合到网格截面**生成普通草图图元。

![从网格切片到草图轮廓](./assets/controls.svg)

- 选择曲线类型，在截线上点选起点和终点。尖角处分段拟合，平滑过渡处使用相切连接。

- 闭合端点可获得实体拉伸轮廓，保留开放链可用于曲面放样。要移动切片，在时间轴编辑**网格截面**特征。
