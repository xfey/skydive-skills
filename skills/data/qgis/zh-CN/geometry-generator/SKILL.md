---
name: qgis-geometry-generator
title: "几何图形生成器符号图层"
description: "在符号内绘制派生点、边界与缓冲区，保留原始要素。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["面内点", "环线", "缓冲面", "符号图层类型", "几何图形生成器"]
sources:
  - title: "QGIS 3.44 · 符号选择器"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/style_library/symbol_selector.html#the-geometry-generator"
  - title: "QGIS 3.44 · 表达式函数"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/expressions/functions_list.html#geometry-functions"
---

# 几何图形生成器符号图层

绘制时才计算几何表达式，选择与属性编辑仍作用于源几何。

1. 按 **F7** 进入 **符号系统**，点符号并用 **+** 添加符号图层。将 **符号图层类型** 设为 **几何图形生成器**。保留原符号图层可同时显示两种形状。

2. 对面选 **点 / 点集**，输入 `point_on_surface($geometry)` 在面内放标记。凹面的质心可能落到外部。

![绘制时的派生形状](./assets/controls.svg)

3. 线输出可对面用 `boundary($geometry)` 并设置环线样式。选 **多边形/多边形集** 时，在地图单位模式下可用 `buffer($geometry,10)` 绘制线缓冲区。

4. 结果类型需与表达式一致，再编辑子符号。需要独立数据集时在数据处理工具箱运行 **几何图形表达式**。
