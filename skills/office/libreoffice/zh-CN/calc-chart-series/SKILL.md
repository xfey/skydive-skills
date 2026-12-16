---
name: libreoffice-calc-chart-series
title: "图表系列、XY 轴与刻度"
description: "分别映射 X 与 Y 数值并指定数值轴边界。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "图表向导", "XY 散点图", "坐标轴刻度"]
sources:
  - title: "图表向导 - 数据序列"
    url: "https://help.libreoffice.org/latest/zh-CN/text/schart/01/wiz_data_series.html"
  - title: "图表类型 XY"
    url: "https://help.libreoffice.org/latest/zh-CN/text/schart/01/type_xy.html"
  - title: "缩放比例"
    url: "https://help.libreoffice.org/latest/zh-CN/text/schart/01/05040201.html"
---

# 图表系列、XY 轴与刻度

选中数据，执行`插入 > 图表`。两个方向都需要按数值定位时用 XY 散点图。

1. 折线图按分类等距排列，XY 图会保留各 X 数值之间的不等距离。

2. 在数据系列步骤选中系列，分别指定名称、X 值和 Y 值区域。两组观测值需一一对应。

![X 值 · Y 值 · XY 坐标轴](./assets/calc-chart-series.svg)

3. 添加另一个系列可指定独立的 X 范围。调整系列顺序会改变图例和绘制次序。

4. 双击图表后再双击数值轴。在刻度页取消自动范围，指定最小值、最大值或主要间隔。
