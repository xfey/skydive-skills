---
name: numbers-pivot-calculations
title: "透视汇总、百分比与按字段总计"
description: "区分汇总函数、百分比分母、累计顺序与比较基准。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["汇总方式", "显示为", "按字段总计", "差额"]
sources:
  - title: "在 Mac 上的 Numbers 表格中更改数据透视表数据排序、成组的方式等 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan60cc92dcc/mac"
  - title: "在 Mac 上的 Numbers 表格中使用表格单元格中的数据计算值 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/calculate-values-using-data-in-table-cells-tan727173a8/15.4/mac/1.0"
  - title: "在 Mac 上的 Numbers 表格中创建表格快照 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tandce4782b0/mac"
---

# 透视汇总、百分比与按字段总计

区分汇总函数、百分比分母、累计顺序与比较基准。

1. 在`整理 > 透视选项 > 值`中点按度量旁的**编辑详细信息**。**汇总方式**决定函数，例如总和或平均值。

2. 用**显示为**进行第二层计算。占总计的百分比以整体结果为分母。计算横向占比用行合计的百分比，计算纵向占比用列合计的百分比。

3. 小计为 20 时，按总计 100 得 20%，按行合计 40 得 50%，按列合计 80 得 25%。单元格的百分比格式无法指定分母。

![值 → 20 · 30 · 50 → 合计 = 100 · 占总计比例 → 20% · 30% → 50% · 累计 → 20 → 50 → → 100](./assets/diagram.svg)

4. 选取**按字段总计**或**按字段总计的百分比**，再指定沿哪个字段累计。按时间先后排列日期群组后读取累计结果。

5. 若要计算与基准的差额，可用`编辑 > 拷贝快照`，粘贴后添加比较列。金额在 B 列时，用 `=B3-B2` 比较相邻行，用 `=B3-$B$2` 比较固定基准。
