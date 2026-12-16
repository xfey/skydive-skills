---
name: excel-pivot-year-over-year
title: "数据透视表：用差异与差异百分比计算同比"
description: "设置基本字段和上一项，对齐同期数据并识别基期缺失或为零的情况。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [数据透视表, 同比, 差异百分比, 上一个]
sources:
  - title: "在数据透视表值字段中显示不同的计算 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/show-different-calculations-in-pivottable-value-fields"
---

# 数据透视表：用差异与差异百分比计算同比

同比计算要求同一行对应相同期间。源日期在 A2 时，分别用 `=YEAR(A2)` 和 `=MONTH(A2)` 生成 **年份** 和 **月序** 两列，并向下填充。

1. 选 `插入 > 数据透视表`。将月序放到 **行**、年份放到 **列**，金额放入 **值** 三次，均设为求和。

2. 将年份升序排列，保留两个年份，在年份下方放置 **∑ 值**。
3. 右键第二组数值，选 `值显示方式 > 差异`。**基本字段** 选年份，**基本项** 选 **（上一个）**。

![同一行比较两年同月](./assets/pivot-year-over-year.svg)

4. 第三组改用 **差异百分比**，基本字段和基本项不变。Mac 可在 **更多选项** 中找。在 `值字段设置 > 数字格式` 设置百分比精度。

5. 首年无可比值，上年为零时增幅无定义。若年份不连续，先核对两个年份是否相邻，避免把跨年变化误读为同比。
