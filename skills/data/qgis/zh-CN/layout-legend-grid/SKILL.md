---
name: qgis-layout-legend-grid
title: "布局图例过滤、坐标网格与框架"
description: "控制图例符号范围，按指定网格 CRS 在图框旁标记坐标。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["图例", "自动更新", "网格", "框架", "绘制坐标"]
sources:
  - title: "QGIS 3.44 · 布局图例"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/print_layout/layout_items/layout_legend.html"
  - title: "QGIS 3.44 · 布局地图项"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/print_layout/layout_items/layout_map.html#grids"
---

# 布局图例过滤、坐标网格与框架

图例通过链接地图跟随图面内容。坐标网格属于地图项本身。

1. 布局中用 **添加项 → 添加图例**。在 **项属性** 指定 **地图**。勾选 **自动更新** 跟随图层树，关闭后可在图例内删除、改名和排序。

2. 按地图内容过滤图例时勾选 **仅显示当前地图内容关联的图例项**。生成地图集时还可将图例项限制到当前覆盖多边形内。

![图面过滤与图框标注](./assets/controls.svg)

3. 选地图项，用 **项属性 → 网格 → + → 修改网格**。设网格 CRS 与 X、Y 间隔。地理格网即使叠在投影地图上也用度。

4. 在 **框架** 选刻度或 **斑马线**。勾选 **绘制坐标**，设置标注边和精度，在纸面预留框外数字的空间。
