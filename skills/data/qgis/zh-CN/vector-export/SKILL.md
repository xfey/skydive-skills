---
name: qgis-vector-export
title: "要素另存为与地理包图层打包"
description: "导出单层子集并调整结构，或把多个矢量层及样式打包保存。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["选择集", "要素另存为", "打包图层", "图层名", "选中的要素另存为"]
sources:
  - title: "QGIS 3.44 · 创建图层"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/managing_data_source/create_layers.html#creating-new-layers-from-an-existing-layer"
  - title: "QGIS 3.44 · 数据库算法"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/processing_algs/qgis/database.html#package-layers"
---

# 要素另存为与地理包图层打包

矢量导出写入数据，保存 QGIS 工程则记录这些数据集的引用。

1. 右键图层选 **导出 → 要素另存为**。指定格式、路径，地理包表再指定唯一的 **图层名**。只导出选集可选 **选中的要素另存为**。

2. 设置输出 CRS 可转换坐标。选取保留字段并指定导出名。已有地理包需区分替换单表与覆盖整个文件。

![从图层选择到文件](./assets/controls.svg)

3. 在 **数据处理 → 工具箱** 对多个矢量输入运行 **打包图层**。指定目标 `.gpkg`，启用 **将图层样式保存到地理包** 可一起存入样式。

4. 勾选 **仅保存选中的要素** 后，有选集的层导出选集，没有选集的层仍导出全部要素。在 **浏览器** 展开地理包可逐表加载。
