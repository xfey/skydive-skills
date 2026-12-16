---
name: qgis-terrain-derivatives
title: "高程模型的山体阴影、坡度、坡向与等值距"
description: "选取地形派生量，协调水平、垂直与角度单位。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["坡度", "坡向", "等值线", "栅格分析", "山体阴影"]
sources:
  - title: "QGIS 3.44 · GDAL 栅格分析"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/processing_algs/gdal/rasteranalysis.html#hillshade"
  - title: "QGIS 3.44 · GDAL 栅格提取"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/processing_algs/gdal/rasterextraction.html#contour"
---

# 高程模型的山体阴影、坡度、坡向与等值距

DEM 提供高程。阴影表示光照，坡度表示陡缓，坡向表示下坡方向。

1. 打开 **数据处理 → 工具箱 → GDAL → 栅格分析**。使用合适的投影 DEM 并统一垂直与水平单位。在 **山体阴影** 设光源方位与仰角，生成阴影波段。

2. 运行 **坡度** 时可选度或百分比。百分比为 `100 × 高差 / 水平距离`，45° 即 100%。阴影亮度还受光源影响。

![高程表面的派生量](./assets/controls.svg)

3. **坡向** 默认从北顺时针量，东为 90°。平坦像元无下坡方向，设置无数据值时应与朝北像元区分。

4. 搜索 GDAL **等值线**，设置高程波段、间隔、偏移与高程字段。间隔 10、偏移 2 时，线沿高程 2、12、22 等级别生成。
