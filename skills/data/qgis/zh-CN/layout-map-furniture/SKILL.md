---
name: qgis-layout-map-furniture
title: "比例尺分段与指北针对齐"
description: "将距离与方向指示项链接到指定地图项，处理地图旋转。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["地图旋转", "比例尺", "指北针", "添加比例尺", "地图"]
sources:
  - title: "QGIS 3.44 · 比例尺"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/print_layout/layout_items/layout_scale_bar.html"
  - title: "QGIS 3.44 · 图片与指北针"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/print_layout/layout_items/layout_image.html"
---

# 比例尺分段与指北针对齐

每个指示项各自引用布局地图。插图和主图的比例尺与北向可能不同。

1. 布局中选 **添加项 → 添加比例尺**。在 **项属性 → 地图** 指定对应地图，再选距离单位并设置分段大小。

2. 在 **线段** 设置零点右侧段数和左侧细分。固定每段距离时纸面长度随比例尺变化，限定宽度范围可让 QGIS 调整每段距离。

![与地图联动的指示项](./assets/controls.svg)

3. 用 **添加项 → 添加指北针**，打开图片旋转设置。启用 **与该地图同步** 并选同一地图。改变 **地图旋转** 时箭头也会转动。

4. **网格北方** 沿投影格网，**真实北方** 指向地图中心处的地理北极方向。图形原本朝侧面时可加旋转偏移修正。
