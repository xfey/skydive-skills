---
name: excel-power-query-latest-record
title: "Power Query：分组依据与组内排序取首行"
description: "用所有行保留组内明细，通过 Table.Sort 多列排序，为每个键取出完整记录。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [Power Query, 分组依据, 所有行, Table.Sort, 去重]
sources:
  - title: "对数据行进行分组 (Power Query) | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/group-rows-of-data-power-query"
  - title: "添加自定义列 (Power Query) | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/add-a-custom-column-power-query"
  - title: "在 Excel for Mac 中导入和形状数据 (Power Query) | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/import-and-shape-data-in-excel-for-mac-power-query"
---

# Power Query：分组依据与组内排序取首行

**分组依据 > 所有行** 将每个键的完整记录保存在嵌套表中。在 Power Query 编辑器（Microsoft 365 Mac 版 16.69+ 或 Windows）中使用键、更新时间、序号、状态四列。时间相同时按序号定序。

1. 用 `转换 > 数据类型` 将更新时间设为 **日期/时间**、序号设为 **整数**。筛掉时间为空的记录。

2. 选 `开始 > 分组依据`，按键分组，新列名填 **历史**，操作选 **所有行**。
3. 选 `添加列 > 自定义列`，列名填 **最新**，输入 `Table.Sort([历史],{{"更新时间",Order.Descending},{"序号",Order.Descending}}){0}`。

![同一时间更新，取序号较大的一行](./assets/power-query-latest-record.svg)

4. 这段 M 表达式取每组排序后下标为 0 的记录。点最新列头的双箭头，同时展开更新时间、序号、状态。

5. 删除历史列，重新指定展开列的类型，点 `开始 > 关闭并上载`。刷新时新记录会整行替换旧记录。
