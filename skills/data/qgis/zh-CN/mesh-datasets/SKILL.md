---
name: qgis-mesh-datasets
title: "网孔标量组、矢量箭头与时间步长"
description: "选择网孔数据集控制颜色与方向，并与时间窗同步。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["标量", "矢量", "时态控制器", "添加网孔图层", "数据集"]
sources:
  - title: "QGIS 3.44 · 网孔数据集"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/working_with_mesh/mesh.html#datasets"
  - title: "QGIS 3.44 · 地图视图"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/map_views/map_view.html#the-temporal-controller-panel"
---

# 网孔标量组、矢量箭头与时间步长

网孔定义顶点和面，数据集组把数值关联到这些元素上，数值可随时间变化。

1. 选 **图层 → 添加图层 → 添加网孔图层**。在 **图层属性 → 符号系统 → 数据集** 用组名旁的图标激活标量或矢量显示，查看单位和值所在位置。

2. 标量显示可打开 **等值线**，设置色带和范围。矢量组也提供模长标量，可用颜色表示强度、箭头表示方向。

![同一网孔的多种显示方式](./assets/controls.svg)

3. 在 **矢量** 选 **箭头** 并设长度缩放。连续流线可选 **简化**（Streamlines）并调整播种密度。显示间距控制绘制密度，网孔分辨率保持原值。

4. 时变数据集可启用时态控制，用 **视图 → 面板 → 时态控制器** 按数据时间间隔推进。静态选择可固定一个时刻进行比较。
