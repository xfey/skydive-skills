---
name: qgis-zonal-sampling
title: "栅格分区统计与点位取样"
description: "把波段统计量附到多边形，或在点位提取像元值。"
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: zh-CN
os: [macos, windows, linux]
tags: ["分区统计", "对栅格值取样", "区域直方图"]
sources:
  - title: "QGIS 3.44 · 栅格分析算法"
    url: "https://docs.qgis.org/3.44/zh-Hans/docs/user_manual/processing_algs/qgis/rasteranalysis.html#zonal-statistics"
---

# 栅格分区统计与点位取样

矢量几何决定取样单位。面分区汇总区域，点要素读取单个位置。

1. 在 **数据处理 → 工具箱** 打开 **分区统计**。指定面输入、栅格与波段。设置字段前缀以区分不同波段的结果。

2. 连续值可选计数、总和、均值。计数反映有效像元贡献，不能直接当作面面积。类别代码可取出现次数最多的值。

![取样覆盖范围](./assets/controls.svg)

3. 用 **区域直方图** 按栅格唯一值生成字段，记录分区内各类像元数。不同代码数量越多，输出列越多。

4. 对点运行 **对栅格值取样**。选点层、栅格层及前缀。输出保留点属性并为各取样波段追加一列。

5. 同一像元内的点可能得到相同值。汇总前把范围外或无数据位置的缺失值与有效零值分开。
