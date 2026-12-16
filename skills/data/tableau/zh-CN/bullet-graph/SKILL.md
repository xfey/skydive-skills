---
name: tableau-bullet-graph
title: "标靶图中的条形、目标线与分布带"
description: "分别指定实际值与目标值的图层，按单元格调整相对目标的区间。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["标靶图", "参考线", "分布带"]
sources:
  - title: "Tableau · 构建标靶图"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/qs_bullet_graphs.htm"
  - title: "Tableau · 添加参考线、参考区间、参考分布和参考箱"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/reference_lines.htm"
---

# 标靶图中的条形、目标线与分布带

标靶图用条形长度表示观测值，用垂直于条形的短线表示目标值。

1. 选择两个单位可比的度量和一个分组维度。在**智能显示**中选**标靶图**，将维度放到**行**。

2. 如果条形使用了错误的度量，右键单击连续轴，选**交换参考线字段**。

![度量 · 目标 · 分布](./assets/controls.svg)

3. 逐单元格编辑参考线。目标值的聚合要匹配其粒度，例如每条记录重复同一目标值时用 `MIN`。

4. 编辑分布，将相对目标的百分比分界设为 60、80 等。使用固定轴时，上限需容纳超出目标的值。
