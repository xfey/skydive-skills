---
name: qgis-buffer-dissolve
title: "缓冲距离、末端点样式与分组融合"
description: "按图层单位生成缓冲区，整体或按键消除内部边界。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["缓冲区", "独立输出", "融合", "线段", "连接样式"]
sources:
  - title: "QGIS 3.44 · 矢量几何"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/processing_algs/qgis/vectorgeometry.html#buffer"
---

# 缓冲距离、末端点样式与分组融合

缓冲区按几何距离构造面，融合将同组面组合为输出要素。

1. 在 **数据处理 → 工具箱** 搜 **缓冲区**，用线性单位合适的投影输入。正距离扩张面，负距离收缩面，狭窄部分可能消失。

2. **线段** 控制每四分之一圆的分段数。设为 5 时整圆约有 20 条边。线可选圆、平或方形末端，并设置拐角的 **连接样式**。

![偏移与内部边界](./assets/controls.svg)

3. 在线端，平头止于末顶点，方头向前延伸一个缓冲距离，圆头补上半圆。

4. 勾选 **融合结果** 可同时消除内部边界。保持关闭则每个输入要素保留自己的缓冲区和属性。

5. 分组时对独立缓冲区运行 **融合**，设置 **融合字段**。留空表示全体一组。勾选 **将不相交的要素分开** 让孤立部件各占一行。
