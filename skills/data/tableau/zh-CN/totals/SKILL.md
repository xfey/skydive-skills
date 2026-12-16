---
name: tableau-totals
title: "总计、小计与两次聚合"
description: "选择合计方向，区分基于底层行重算与对可见单元格再次聚合。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["合计", "小计", "汇总依据"]
sources:
  - title: "Tableau · 显示合计"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/calculations_totals_grandtotal_turnon.htm"
  - title: "Tableau · 将高级分析应用于视图（分析窗格）"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/environ_workspace_analytics_pane.htm"
---

# 总计、小计与两次聚合

各组记录数不同时，所有记录的平均值可能不同于各组平均值的平均。

1. 在交叉表中从**分析**窗格拖出**合计**。放到**行总计**生成合计列，放到**列总计**生成合计行。

2. 维度嵌套时放到**小计**。用**分析 → 合计**将行合计移至左侧或列合计移至顶部。

![组均值 · 自动 · 汇总依据](./assets/controls.svg)

3. **自动**按合计粒度重新计算度量。若一组三行均值为 4，另一组一行为 8，总体平均值为 5。

4. 右键单击度量，选**汇总依据 → 平均值**得到等权结果 6。**全部汇总依据**可统一设置支持的度量。表计算仅支持自动合计。
