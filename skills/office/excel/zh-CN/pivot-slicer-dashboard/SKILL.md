---
name: excel-pivot-slicer-dashboard
title: "数据透视表：计算字段与切片器报表连接"
description: "用源字段建立计算字段，通过报表连接让切片器控制共用缓存的多张数据透视表。"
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

# 数据透视表：计算字段与切片器报表连接

普通数据透视表按汇总后的源字段计算新字段。共用缓存的透视表可共用切片器。示例字段为组别、类型、季度、标记、基数、偏移。

1. 在源数据中单击，选 `插入 > 数据透视表`，放到 **新工作表**。Windows 上不要勾选 **将此数据添加到数据模型**。传统计算字段适用于非 OLAP 数据源。
2. 在 **数据透视表字段** 窗格，将 **组别** 拖到 **行**，**季度** 拖到 **列**，**基数** 拖到 **值**，**类型** 拖到 **筛选器**。若基数显示为计数，先把文本数值转为数字，刷新后选 `值字段设置 > 值汇总方式 > 求和`。

![原表中的行、列、筛选器和值字段](./assets/fields.svg)

3. 选 `数据透视表分析 > 字段、项目和集 > 计算字段`。名称填 **差值**，将 `=0` 换成 `=基数-偏移`，点 **添加**、**确定**。每组都用基数合计减偏移合计。将基数移出 **值** 区，只显示差值。
4. 保持类型全选，把整张数据透视表复制到右侧空白处。副本与原表共用缓存。在副本中移除组别，把类型从 **筛选器** 拖到 **行**。
5. 选 `插入 > 切片器`，勾选 **标记**。打开 `切片器 > 报表连接`，勾选两张透视表。若缺少一张，检查数据源与缓存是否一致。用 **清除筛选器** 取消切片器选择。

![一个切片器控制两种布局，两表总计一致](./assets/linked.svg)
