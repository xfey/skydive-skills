---
name: qgis-terrain-3d
title: "3D 地图地形与矢量拉伸"
description: "用栅格 DEM 渲染地形，控制拉伸多边形底部与地面的关系。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["DEM", "海拔限制", "拉伸", "新建3D地图视图", "地形"]
sources:
  - title: "QGIS 3.44 · 3D 地图视图"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/map_views/3d_map_view.html#terrain"
  - title: "QGIS 3.44 · 3D 符号"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/style_library/3d_symbols.html#polygon-layers"
---

# 3D 地图地形与矢量拉伸

地形高程定义地表，矢量海拔限制决定要素底部位置，拉伸从底部向上增加高度。

1. 工程使用投影 CRS 时，按 **⌘⌥M**（**Ctrl+Alt+M**）打开 **视图 → 3D地图视图 → 新建3D地图视图**。在 3D 工具栏打开 **配置 → 地形**。

2. 选 **DEM（栅格图层）** 和高程数据源。单位一致时先把 **垂直比例** 设为 1，增大可夸张起伏。地形晕渲可增加方向光影。

![地面、底部与拉伸](./assets/controls.svg)

3. 在面图层 **图层属性 → 3D视图** 选 **单一符号**。**海拔限制** 选地形时贴地，相对时叠加几何 Z，绝对时独立使用要素高程。

4. **拉伸** 可设固定高度或用数据定义重设绑定高度字段。海拔约束按质心时每个要素取一次地面值，按顶点时底边随地表变化。
