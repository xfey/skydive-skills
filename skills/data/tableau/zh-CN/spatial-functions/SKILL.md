---
name: tableau-spatial-functions
title: "空间点、连线、缓冲区与距离"
description: "用坐标生成空间字段，分别计算数值距离和缓冲区几何。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["MAKEPOINT", "MAKELINE", "BUFFER", "DISTANCE"]
sources:
  - title: "Tableau · 空间函数"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/functions_functions_spatial.htm"
  - title: "Tableau · 为地图创建地理层"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/maps_marks_layers.htm"
  - title: "Tableau · 计算入门指南"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/calculations_calculatedfields_create.htm"
---

# 空间点、连线、缓冲区与距离

空间计算可以返回用于地图的几何对象，或用于标签和筛选器的数值。

1. 用**分析 → 创建计算字段**。将 `[P]` 定义为 `MAKEPOINT([Lat],[Lon])`，十进制度数的纬度在前。再用第二组坐标创建 `[Q]`。

2. 将 `MAKELINE([P],[Q])` 放入地图，把配对标识放到**详细信息**。连线直接连接端点，不沿街道网络规划。

![MAKEPOINT · MAKELINE · BUFFER](./assets/controls.svg)

3. 用 `DISTANCE([P],[Q],'km')` 生成数值标签，或与正数参数 `[Radius]` 比较，按距离筛选。

4. `BUFFER([P],[Radius],'km')` 返回多边形。将其拖至**添加标记层**，移到点下方并降低不透明度以显示重叠。
