---
name: excel-pivot-slicer-dashboard
title: "用一个切片器联动地区和产品利润表"
description: "在数据透视表中添加利润计算字段，用报表连接让两张透视表共用渠道切片器。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [数据透视表, 切片器, 计算字段, 报表连接, 仪表板]
sources:
  - title: "在数据透视表中计算值 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/calculate-values-in-a-pivottable"
  - title: "使用切片器筛选数据 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/get-started/use-slicers-to-filter-data"
  - title: "How to Create an Excel PivotChart with a Slicer | Leila Gharani"
    url: "https://www.xelplus.com/pivot-slicer-excel/"
  - title: "Excel 表格中数据透视表如何设置报表连接（切片器联动） | 哔哩哔哩"
    url: "https://www.bilibili.com/video/BV1ZK4y1W73G/"
---

# 用一个切片器联动地区和产品利润表

每笔销售占一行，表头依次为 **地区、产品、季度、渠道、销售额、成本**，后两列为数值。

1. 在源数据中单击，选 `插入 > 数据透视表`，放到 **新工作表**。Windows 上不要勾选 **将此数据添加到数据模型**。传统计算字段适用于非 OLAP 数据源。
2. 在 **数据透视表字段** 窗格，将 **地区** 拖到 **行**，**季度** 拖到 **列**，**销售额** 拖到 **值**，**产品** 拖到 **筛选器**。若销售额显示为计数，先把文本金额转为数字，刷新后选 `值字段设置 > 值汇总方式 > 求和`。

![产品放在筛选器中，按地区和季度汇总销售额的四个字段区域](./assets/fields.svg)

3. 选 `数据透视表分析 > 字段、项目和集 > 计算字段`。名称填 **利润**，将 `=0` 换成 `=销售额-成本`，点 **添加**、**确定**。每组都用销售额合计减成本合计。将销售额移出 **值** 区，只显示利润。
4. 保持产品全选，把整张数据透视表复制到右侧空白处。副本与原表共用缓存。在副本中移除地区，把产品从 **筛选器** 拖到 **行**。
5. 单击第一张表，选 `插入 > 切片器`，勾选 **渠道**。选中切片器，打开 `切片器 > 报表连接`，勾选两张表。点 **线上** 同时筛选两表，点 **清除筛选器** 恢复全部渠道。

![选择线上渠道后，两张利润表的明细不同，总计一致](./assets/linked.svg)
