---
name: excel-pivot-group-dates-bands
title: "数据透视表：日期周期与数值区间组合"
description: "组合年、季度等时间层级，在另一轴设置数值区间的起点、终点和步长。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [数据透视表, 组合, 季度, 区间, 频数]
sources:
  - title: "对数据透视表中的数据进行分组或取消分组 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/get-started/group-or-ungroup-data-in-a-pivottable"
  - title: "Group Pivot Table Items in Excel - Made Simple"
    url: "https://www.excel-easy.com/examples/group-pivot-table-items.html"
  - title: "Excel 数据透视表教程：数据透视表 4 个区域及其变化规律 - 懒人Excel"
    url: "https://www.lanrenexcel.com/pivot-table-tutorial-4-area/"
---

# 数据透视表：日期周期与数值区间组合

普通数据透视表可用组合创建新的分类层级。示例字段为编号、日期和数值。空白、文本日期或错误值都可能导致无法组合。

1. 选 `插入 > 数据透视表`，使用普通区域或表格。Windows 不勾选 **将此数据添加到数据模型**。

2. 将日期拖到 **列**、数值拖到 **行**、编号拖到 **值**。数字编号在 `值字段设置 > 值汇总方式` 选 **计数**。
3. 右键日期项，选 **组合**。若已自动组合，先 **取消组合**。在 **步长** 中只选 **年** 和 **季度**，以免合并不同年份的同一季度。

![整数分组边界与季度层级](./assets/pivot-group-dates-bands.svg)

4. 右键数值行标签，选 **组合**。设 **起始于** 0、**终止于** 299、**步长** 100。

5. 每组包含下限。整数数据中 100 属于第二组。修改间隔时，右键相应轴的标签，先 **取消组合** 再按新步长组合。
