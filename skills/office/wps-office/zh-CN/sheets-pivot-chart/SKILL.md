---
name: wps-office-sheets-pivot-chart
title: "数据透视图的坐标轴、系列与筛选"
description: "配置分类、系列与汇总字段，通过关联的数据透视表联动筛选。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 表格", "数据透视图", "分类轴", "系列", "筛选"]
sources:
  - title: "数据透视图做动态图表-WPS学堂"
    url: "https://www.wps.cn/learning/course/detail/id/524.html"
  - title: "Use pivot chart to create a dynamic chart"
    url: "https://www.wps.com/academy/use-pivot-chart-to-create-a-dynamic-chart/1864040/"
  - title: "Quickly create dynamic charts with the slicer"
    url: "https://www.wps.com/academy/quickly-create-dynamic-charts-with-the-slicer/1861770/"
---

# 数据透视图的坐标轴、系列与筛选

在表格中点入源数据，选 `插入 > 数据透视图 > 新工作表`。Windows 版从明细创建时会同时生成数据透视表。Mac 版有此入口时同样选数据透视图。

1. 选中图表打开 **数据透视图窗格**。把度量拖到 **值字段**。求和按分类累加金额，计数统计该字段非空的记录数。

2. 将日期拖到分类轴区域，分组字段拖到图例系列区域。簇状柱形图按日期分簇，每簇内按组分柱。

![分类轴 · 系列 · 筛选](./assets/sheets-pivot-chart.svg)

3. 将分组字段从图例移到 **筛选器** 后，图表汇总筛选范围内各组。需要并列对比时将该字段保留在图例中。

4. 可在关联透视表筛选对应字段，也可选 `分析 > 插入切片器`。清除筛选恢复全部项目，源数据改变后需刷新关联透视表。
