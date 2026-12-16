---
name: qgis-layout-atlas
title: "生成地图集、地图控制与文件名表达式"
description: "遍历覆盖要素，调整逐页范围，生成页面标注和导出文件名。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["Coverage图层", "受控于地图集", "导出地图集", "地图集", "生成地图集"]
sources:
  - title: "QGIS 3.44 · 布局与地图集输出"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/print_layout/create_output.html#generate-an-atlas"
  - title: "QGIS 3.44 · 布局地图项"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/print_layout/layout_items/layout_map.html#controlled-by-atlas"
---

# 生成地图集、地图控制与文件名表达式

覆盖图层中每个通过过滤的要素驱动一次布局迭代，每次可包含多页。

1. 打印布局中打开 **地图集** 面板，勾选 **生成地图集**。选择 **Coverage图层**，过滤并排序。**隐藏Coverage图层** 可隐藏其绘制但保留迭代。

2. 选地图项并勾选 **受控于地图集**。大小不一的面可设边距，标准分母用 **预定义比例（最佳适配）**，恒定缩放用 **固定比例**。总览图可保持独立。

![每个覆盖要素驱动一次布局](./assets/controls.svg)

3. 用覆盖字段设 **页面名称**。标注中写 `[% attribute(@atlas_feature,'name') %]`。**输出文件表达式** 可用 `'map_' || to_string(@atlas_featurenumber)` 生成不同名称。

4. 用 **地图集 → 预览地图集** 逐个翻阅。选 **地图集导出为图像** 分文件输出，或选 **地图集导出为PDF文件**。单文件 PDF 忽略逐要素文件名。
