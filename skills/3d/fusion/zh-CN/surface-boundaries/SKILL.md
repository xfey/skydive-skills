---
name: fusion-surface-boundaries
title: "曲面拉伸、放样、面片与修剪边界"
description: "创建开放曲面、填补边界环，并将曲面延伸至修剪交线以外。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["曲面", "面片", "放样", "修剪"]
sources:
  - title: "Autodesk Fusion · 拉伸曲面体"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Patch/files/SFC-EXTRUDE.htm"
  - title: "Autodesk Fusion · 对曲面体放样"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Patch/files/SFC-LOFT.htm"
  - title: "Autodesk Fusion · 为曲面体上的开放区域创建面片"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Patch/files/SFC-PATCH.htm"
  - title: "Autodesk Fusion · 延伸曲面实体"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Patch/files/SFC-EXTEND.htm"
  - title: "Autodesk Fusion · 修改曲面体"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Patch/files/SFC-TRIM.htm"
---

# 曲面拉伸、放样、面片与修剪边界

在**设计 → 曲面**中，曲面体没有壁厚，自由边可作为后续工具的边界。

- **创建 → 拉伸**沿直线方向延伸曲线。开放链生成片状曲面，闭合轮廓生成两端开口的侧壁。

- **创建 → 放样**跨接有序曲线或边。选**轨道**约束边界走向，选**中心线**引导截面朝向。

![构建曲面边界](./assets/controls.svg)

- **创建 → 面片**填充闭合边界。相对邻面设 G0、G1 或 G2。用**内部轨道/点**控制内部形状并保持边界。

- **修改 → 延伸**可按**自然**或**相切**方式延续所选边。在**修改 → 修剪**中先选切割工具，再单击要删除的部分。
