---
name: qgis-point-cloud-rendering
title: "点云分类、显示密度与三角化"
description: "按点属性或三角化表面渲染，协调屏幕误差与显示密度。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["分类", "最大误差", "三角化", "添加点云图层", "RGB"]
sources:
  - title: "QGIS 3.44 · 点云"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/working_with_point_clouds/point_clouds.html#symbology-properties"
  - title: "QGIS 3.44 · 3D 地图视图"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/map_views/3d_map_view.html"
---

# 点云分类、显示密度与三角化

点大小改变单点绘制范围，最大误差影响 QGIS 请求的样点密度。

1. 用 **图层 → 添加图层 → 添加点云图层** 加载支持的 LAS 或 LAZ 源。索引生成后按 **F7** 打开 **符号系统**，查看可用点属性。

2. 选 **分类** 按类别代码着色并隐藏多余类别。已有颜色属性可选 **RGB**，也可按 Z 等数值属性着色显示高程渐变。

![取样密度与表面边线](./assets/controls.svg)

3. 分别调整 **点大小** 和 **最大误差**。减小允许的间隙会绘制更多点。**3D视图** 中的 **点预期** 限制渲染点数。

4. 勾选 **渲染为表面 (三角化)** 可连接样点。限制三角形边长可让稀疏处保留间隙，避免连到远处点群。
