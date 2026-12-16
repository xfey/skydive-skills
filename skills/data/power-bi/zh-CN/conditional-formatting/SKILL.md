---
name: power-bi-conditional-formatting
title: "条件格式中的颜色、数据条、图标与链接"
description: "用聚合值或 DAX 表达式控制表格及矩阵单元格的外观。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["条件格式", "数据条", "图标", "字段值", "Web URL"]
sources:
  - title: "在表格和矩阵中应用条件格式 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/desktop-conditional-table-formatting"
  - title: "向表或矩形图添加超链接 (URL) | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/create-reports/power-bi-hyperlinks-in-tables"
---

# 条件格式中的颜色、数据条、图标与链接

显示列和格式依据字段可以不同，两者都按当前单元格粒度求值。

1. 选择表或矩阵，打开值字段菜单 → **条件格式 → 背景色**或**字体颜色**。

2. 选**渐变**生成连续色阶。设最小值、最大值，正负数可将中间值设为零。

![同一数值的三种编码](./assets/controls.svg)

3. 用**规则**划分区间。比率阈值 80% 应选**数字**并填 `0.8`。**百分比**表示在数据范围内的相对位置。

4. 用**字段值**时可将文本度量值 `Tint = IF([Delta] < 0, "#FF907D", "#59D6B2")` 作为颜色依据。

5. **数据条**显示大小，**图标**标记区间。选择 **Web URL** 并指定网址字段，可让显示文本成为链接。
