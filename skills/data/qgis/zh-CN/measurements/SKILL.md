---
name: qgis-measurements
title: "椭球测量与平面几何表达式"
description: "为交互测量、面积和长度计算选择测量面及单位。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["$area", "area($geometry)", "length($geometry)", "测量", "椭球"]
sources:
  - title: "QGIS 3.44 · 地图视图"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/map_views/map_view.html#measuring"
  - title: "QGIS 3.44 · 表达式函数"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/expressions/functions_list.html#geometry-functions"
---

# 椭球测量与平面几何表达式

画布坐标系、工程椭球和几何坐标系分别影响不同的计算。

1. 在 **工程 → 工程属性 → 通用 → 测量** 设置 **椭球**、距离和面积单位。选 **无/平面** 关闭椭球计算。

2. 按 **⌘⇧J**（**Ctrl+Shift+J**）执行 **视图 → 测量 → 测量面积**，或按 **⌘⇧M**（**Ctrl+Shift+M**）用 **测量线**。逐点单击，右键结束。

![测量面](./assets/controls.svg)

3. 字段计算器中的 `$area` 与 `$length` 遵循工程椭球及相应输出单位。仅改变显示 CRS 不会重写已存数值。

4. 用 `area($geometry)`、`length($geometry)` 按几何 CRS 做平面计算。地理坐标得到平方度或度。要按米计算平面量，先转换到合适的投影坐标系。
