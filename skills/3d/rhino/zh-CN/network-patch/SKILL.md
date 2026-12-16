---
name: rhino-network-patch
title: "网线公差与嵌面拟合"
description: "对有序双向网线或散布的曲线与点进行曲面拟合。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["NetworkSrf", "Patch", "网线", "嵌面", "硬度", "公差"]
sources:
  - title: "McNeel · Rhino 8 · NetworkSrf"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/networksrf.htm"
  - title: "McNeel · Rhino 8 · Patch"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/patch.htm"
---

# 网线公差与嵌面拟合

**曲面 → 网线** `_NetworkSrf` 使用两组曲线。每条线都要与另一组的所有线相交，同组线不能相交。

- 用**不自动排序**分组选线。**边缘曲线**与**内部曲线**分别设公差。内部断面噪声影响边界时可放宽内部公差。

- 在**边缘设定**中按高亮边对应 A/B/C/D。有相邻曲面时可逐边指定位置、正切或曲率。独立曲线没有相邻曲面法线。

![网线公差与嵌面拟合 · 网线 / 嵌面](./assets/controls.svg)

- **嵌面** `_Patch` 可拟合曲线与点。缩小**取样点间距**增加采样，提高 U/V 跨距数允许局部弯曲，增大**硬度**则抵抗变形。

- 可**选取起始曲面**作为基础，加大**起始曲面拉力**使结果更接近原面。**自动修剪**寻找外环，可在预览中观察边界。
