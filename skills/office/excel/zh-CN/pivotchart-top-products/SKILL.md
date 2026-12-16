---
name: excel-pivotchart-top-products
title: "数据透视图：前 N 项值筛选与动态排序"
description: "按值字段的汇总结果筛选前 N 项，随报表筛选条件切换图表排名。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [数据透视图, 前十项, 值筛选, 排名]
sources:
  - title: "创建数据透视图 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/get-started/create-a-pivotchart"
  - title: "筛选数据透视表中的数据 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/get-started/filter-data-in-a-pivottable"
  - title: "Excel 数据透视表教程：数据透视表 4 个区域及其变化规律 - 懒人Excel"
    url: "https://www.lanrenexcel.com/pivot-table-tutorial-4-area/"
---

# 数据透视图：前 N 项值筛选与动态排序

数据透视表的值筛选按当前报表筛选范围内的汇总值排名。示例字段为组别、项目、金额，同一项目的多条明细先求和再参与排名。

1. 选 `插入 > 数据透视表`。将项目放入 **行**，组别放入 **筛选器**，金额放入 **值**，确认汇总方式为 **求和**。

2. 打开项目字段下拉菜单，选 `值筛选 > 前 10 项`。Mac 可右键项目，选 `筛选 > 前 10 项`。
3. 设为 **前**、**5**、**项**，依据选金额求和字段。右键金额，选 `排序 > 降序`。

![汇总值降序排列的前五项](./assets/pivotchart-top-products.svg)

4. 单击透视表。Windows 选 `数据透视表分析 > 数据透视图 > 柱形图 > 簇状柱形图`。Mac 直接基于选中的透视表插入簇状柱形图。

5. 切换透视表上方的组别，图表随之按区重排。若第五名并列，可能显示超过五项。
