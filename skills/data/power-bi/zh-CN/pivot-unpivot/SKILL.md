---
name: power-bi-pivot-unpivot
title: "透视、逆透视与动态列集"
description: "把列标题转成属性行，转回宽表时处理重复单元格。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["Power Query", "逆透视列", "取消透视其他列", "透视列"]
sources:
  - title: "取消透视列 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-query/unpivot-column"
  - title: "列透视 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-query/pivot-columns"
  - title: "Power BI Desktop 中的查询概述 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-query-overview"
---

# 透视、逆透视与动态列集

长表把不断增加的属性名收进一列，可直接用作轴或切片器。

1. 在 Power Query 编辑器用 `Ctrl` 选择值列，再选**转换 → 逆透视列**。重命名**属性**和**值**，设置各列类型。

2. 若键固定而列标题会增加，右键单击键列 → **取消透视其他列**。刷新时新增的非键列也会参与转换。

![一个键与两个属性](./assets/controls.svg)

3. 若只转换固定的值列，可用 `Table.Unpivot` 显式列出列名。空值单元格不会产生属性行。

4. 反向转换时选属性列 → **转换 → 透视列**，指定**值列**。剩余各列共同标识输出行。

5. 每格只有一个值时选**高级 → 不聚合**。一格对应多行时，选择聚合方式或补上缺失的键来保留明细。
