---
name: qgis-crs-assignment
title: "工程 CRS、图层 CRS 与重投影"
description: "区分动态投影显示、重新解释源坐标和生成坐标转换后的图层。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["工程 CRS", "设置图层CRS", "重投影图层", "CRS", "根据图层设置工程CRS"]
sources:
  - title: "QGIS 3.44 · 坐标参照系"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/working_with_projections/working_with_projections.html#layer-coordinate-reference-systems"
  - title: "QGIS 3.44 · 矢量通用算法"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/processing_algs/qgis/vectorgeneral.html#reproject-layer"
---

# 工程 CRS、图层 CRS 与重投影

CRS 规定坐标数值的含义。坐标运算负责在不同坐标系间转换数值。

1. 点状态栏 CRS 或打开 **工程 → 工程属性 → CRS** 设置画布坐标系。源坐标系已知的图层会动态投影，存储的顶点坐标保持原值。

2. 源信息缺失或有误时，按 **⌘⇧C**（**Ctrl+Shift+C**）打开 **图层 → 设置图层CRS**，指定已知源 CRS。把度标成米会让图层错位。

![更改 CRS 的影响](./assets/controls.svg)

3. 要让画布采用可靠图层的坐标系，选 **图层 → 根据图层设置工程CRS**。其他图层会随之调整显示。

4. 需要新矢量坐标时在 **数据处理 → 工具箱** 搜 **重投影图层**，指定目标 CRS 与输出。例如赤道上东经 1° 在 EPSG:3857 中的东坐标约为 111319.49 米。
