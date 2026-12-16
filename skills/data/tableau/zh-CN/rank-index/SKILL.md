---
name: tableau-rank-index
title: "INDEX、并列排名与后置筛选"
description: "区分标记位置与数值名次，在后置筛选时保留完整计算范围。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["INDEX", "RANK", "RANK_DENSE", "表计算筛选器"]
sources:
  - title: "Tableau · 表计算函数"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/functions_functions_tablecalculation.htm"
  - title: "Tableau · 表计算"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/calculations_tablecalculations.htm"
  - title: "Tableau · Tableau 的操作顺序"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/order_of_operations.htm"
---

# INDEX、并列排名与后置筛选

位置取决于遍历次序，排名比较同一分区内的聚合值。

1. 将成员放到**行**。用**分析 → 创建计算字段**创建 `INDEX()`，放到**文本**并设**计算依据 → 表(向下)**，序号从 1 开始。

2. 数值 9、7、7、3 用 `RANK(SUM([Value]),'desc')` 得到 1、2、2、4，`RANK_DENSE` 得到 1、2、2、3。Null 不参与排名。

![INDEX() · RANK() · RANK_DENSE()](./assets/controls.svg)

3. 把 `RANK(SUM([Value])) <= [N]` 筛为真可保留并列项。若要限制标记个数，先降序排序再把 `INDEX() <= [N]` 筛为真。

4. 在筛选器胶囊的**计算依据**选**特定维度**，勾选成员、保留父级分区，让每个父级单独截取。
