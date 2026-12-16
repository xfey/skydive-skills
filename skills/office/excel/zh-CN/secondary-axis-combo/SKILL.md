---
name: excel-secondary-axis-combo
title: "用次坐标轴组合图对照销售额与毛利率"
description: "用簇状柱形图表示销售额，用折线表示毛利率，分别设置金额和百分比刻度。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [组合图, 次坐标轴, 簇状柱形图, 折线图, 毛利率, 坐标轴刻度]
sources:
  - title: "在 Excel 图表中添加或删除次坐标轴 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/office/excelexp/add-or-remove-a-secondary-axis-in-a-chart-in-excel"
  - title: "更改现有图表的图表类型 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/change-the-chart-type-of-an-existing-chart"
  - title: "更改图表中的垂直（数值）轴的刻度 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/office/change-the-scale-of-the-vertical-value-axis-in-a-chart"
---

# 用次坐标轴组合图对照销售额与毛利率

**A1:D5** 分别为月份、销售额、成本、毛利率。**D2** 输入 `=IF(B2=0,NA(),(B2-C2)/B2)`，向下填充，设为 **百分比**。示例销售额最高 90,000，毛利率最高 32%。

1. 选 **A1:B5**，按住 **Cmd**（Windows **Ctrl**）再选 **D1:D5**。在 `插入 > 图表` 中选 **簇状柱形图**。此时毛利率与销售额共用刻度，几乎贴着横轴。
2. 选 `图表设计 > 更改图表类型 > 组合`。Windows 将销售额设为 **簇状柱形图**，毛利率设为 **折线图**，只给毛利率勾选 **次坐标轴**。Mac 选柱形与折线的组合，再右键单击折线，选 `设置数据系列格式 > 系列选项 > 次坐标轴`。

![销售额柱形读左轴，毛利率折线读右轴](./assets/chart.svg)

3. 分别右键单击两条纵轴，选 `设置坐标轴格式 > 坐标轴选项`。左轴 **边界** 设 **0–100000**，主要单位 **25000**。右轴设 **0–0.4**，主要单位 **0.1**。在 **数字** 下选 **百分比**，小数位数设 0。
4. 选 `图表设计 > 添加图表元素 > 坐标轴标题`，给两条纵轴标明单位。标题颜色与对应系列一致，只保留主要水平网格线。下期数据超过上限时，将边界改回 **自动**。

![同一条网格线在左轴代表 50,000，在右轴代表 20%](./assets/scales.svg)
