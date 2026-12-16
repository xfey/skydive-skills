---
name: qgis-virtual-layers
title: "使用 SQLite 与 SpatiaLite 查询虚拟图层"
description: "通过 SQL 构建动态查询层，指定稳定要素 ID、几何列与 CRS。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["SQLite", "SpatiaLite", "虚拟图层", "查询", "嵌入式图层"]
sources:
  - title: "QGIS 3.44 · 创建图层"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/managing_data_source/create_layers.html#creating-virtual-layers"
---

# 使用 SQLite 与 SpatiaLite 查询虚拟图层

虚拟图层通过 SQLite 和 SpatiaLite 读取其他数据源，查询生成只读结果。

1. 打开 **图层 → 添加图层 → 添加/编辑虚拟图层**。用双引号引用已加载图层名，或把定义导入 **嵌入式图层**，解除对图层树的依赖。

2. 在 **查询** 中按源名称改写 `SELECT id, ST_Centroid(geometry) AS geom FROM "polygons" WHERE id IS NOT NULL`，先 **测试** 再添加。

![查询中的几何变化](./assets/controls.svg)

3. 空间 SQL 函数读取输入几何的坐标。按距离阈值比较时，先把两侧几何转到同一合适投影 CRS。

4. 将结果中唯一的整数列指定为 **唯一标识符列**。若识别失败，指定 `geom`、点几何和输入 CRS。质心沿用源坐标系。

5. 连接可能重复 ID，应选连接后仍唯一的键。分组计数没有空间列时选 **无几何图形**。导出查询结果即可生成可编辑的固定副本。
