---
name: qgis-grouped-statistics
title: "按类别统计与几何聚合"
description: "生成分组统计表，或用表达式逐字段构建聚合要素。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["输入行", "按类别统计", "聚合", "类别字段", "融合"]
sources:
  - title: "QGIS 3.44 · 矢量分析"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/processing_algs/qgis/vectoranalysis.html#statistics-by-categories"
  - title: "QGIS 3.44 · 矢量几何"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/processing_algs/qgis/vectorgeometry.html#aggregate"
---

# 按类别统计与几何聚合

类别键可由多列组成，每种不同的值组合对应一个结果组。

1. 在 **数据处理 → 工具箱** 搜 **按类别统计**。设 **类别字段**，再选待统计数值字段。只要计数时将统计值字段留空。

2. 数值字段可得总和、均值等，文本字段可得长度等不同统计量。结果为按类别标识的表。

![按键分组](./assets/controls.svg)

3. 需要空间输出时打开 **聚合**，按 `"class"` 或表达式分组。分组表达式用 `NULL` 可把全部要素归为一组。

4. 在字段映射中用 `first_value` 保留组键、`sum` 求数值和并指定输出类型。多部件内部可保留独立几何块。要去掉接缝可用 **融合**。
