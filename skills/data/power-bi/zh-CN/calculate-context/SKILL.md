---
name: power-bi-calculate-context
title: "CALCULATE、上下文转换与视觉对象总计"
description: "指定分母移除哪些筛选，以及保留哪些外部选择。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["CALCULATE", "筛选上下文", "ALLSELECTED", "ALLEXCEPT", "REMOVEFILTERS"]
sources:
  - title: "CALCULATE | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/dax/calculate-function-dax"
  - title: "ALLSELECTED | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/dax/allselected-function-dax"
  - title: "了解 Power BI Desktop 中的 DAX 基础知识 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-quickstart-learn-dax-basics"
  - title: "创建和使用参数以可视化 Power BI Desktop 中的变量 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-what-if"
---

# CALCULATE、上下文转换与视觉对象总计

`CALCULATE` 在修改后的筛选条件下求值。修饰符指定的表或列决定作用范围。

1. 在**建模 → 新建度量值**定义 `N = COUNTROWS(Fact)`。矩阵行放 `Dim[Group]`，维度到事实表需有活动关系。

2. `CALCULATE([N], Dim[Group]="A")` 覆盖该列原有筛选。用 `KEEPFILTERS` 包住条件可改取交集。

![矩阵当前行为 A，切片器选中 A 和 B](./assets/controls.svg)

3. `CALCULATE([N], REMOVEFILTERS(Dim[Group]))` 清除组筛选。此处也能用 `ALL(Dim[Group])`，后者还可返回表。

4. `ALLEXCEPT(Dim, Dim[Year])` 在该表保留年筛选。求外部选区内占比用 `DIVIDE([N], CALCULATE([N], ALLSELECTED(Dim[Group])))`。

5. 在逐行迭代中，`CALCULATE(COUNTROWS(Fact))` 把行上下文转为筛选上下文。直接调用 `[N]` 会自动完成转换。
