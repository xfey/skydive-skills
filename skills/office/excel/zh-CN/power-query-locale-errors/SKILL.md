---
name: excel-power-query-locale-errors
title: "Power Query：按区域设置转换类型与保留错误"
description: "分别设置日期和数字的源地区，引用转换结果，单独保留出错行。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [Power Query, 使用区域设置, 保留错误, 日期转换]
sources:
  - title: "设置数据 (Power Query) 的区域设置 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/set-a-locale-or-region-for-data-power-query"
  - title: "添加或更改数据类型 (Power Query) | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/add-or-change-data-types-power-query"
  - title: "删除或保留有错误的行 (Power Query) | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/remove-or-keep-rows-with-errors-power-query"
---

# Power Query：按区域设置转换类型与保留错误

**使用区域设置** 可单独指定某一步转换的解析规则。保留行编号和原文以便排错。示例为美式日期 `04/13/2026` 和德式数字 `1.234,50`。

1. 在 Power Query 编辑器的 **应用的步骤** 中删除过早执行的 **更改的类型**。分别用 `添加列 > 复制列` 复制两列，以下对副本操作。

2. 右键日期副本，选 `更改类型 > 使用区域设置`。数据类型选 **日期**，区域设置选 **英语(美国)**。
3. 金额副本同样操作，选 **小数**、**德语(德国)**。`1.234,50` 应转换为数值 1234.50。

![保留原始文本以便追查转换错误](./assets/power-query-locale-errors.svg)

4. 将查询命名为 **转换结果**。在 **查询** 窗格右键该查询，点 **引用**，新查询命名为 **异常**。选中两列副本，点 `开始 > 保留行 > 保留错误`。

5. 根据原文和编号修正源数据并刷新。像 `04/05/2026` 这样的日期需要单独核对，地区选错也可能得到合法日期。
