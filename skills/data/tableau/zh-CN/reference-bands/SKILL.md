---
name: tableau-reference-bands
title: "参考线、参数区间与参考分布"
description: "按表、区或单元格设置基准，通过参数控件调节阈值。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["分析", "常量线", "平均线", "参考区间", "分布区间"]
sources:
  - title: "Tableau · 将高级分析应用于视图（分析窗格）"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/environ_workspace_analytics_pane.htm"
  - title: "Tableau · 添加参考线、参考区间、参考分布和参考箱"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/reference_lines.htm"
  - title: "Tableau · 创建参数"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/parameters_create.htm"
---

# 参考线、参数区间与参考分布

放置目标决定 Tableau 沿连续轴在哪个范围内重新计算基准。

1. 打开**数据**旁的**分析**窗格。拖入**常量线**指定数值，或拖入**平均线**计算标记均值。按可用目标选择**表**、**区**或**单元格**。

2. 拖入**参考线**。将**值**设为兼容参数，选标签，用**显示参数**调节线的位置。作为基准的字段可放到**详细信息**。

![参考线 · 参考区间 · 分布](./assets/controls.svg)

3. 使用**参考区间**时，在**值 (自)**和**值 (至)**分别指定上下界参数，设置中间填充色。

4. 使用**分布区间**时，选基准值的百分比、百分位、分位数或标准差。置信区间可用数值参数指定置信水平。单击区间外边缘即可编辑。
