---
name: tableau-box-plot
title: "盒形图、须的范围与基础标记"
description: "指定观测粒度，比较四分位点，在 1.5 倍四分位距和数据全距间选择须的范围。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["盒形图", "四分位距", "异常值"]
sources:
  - title: "Tableau · 生成盒形图"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/buildexamples_boxplot.htm"
  - title: "Tableau · 添加参考线、参考区间、参考分布和参考箱"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/reference_lines.htm"
  - title: "Tableau · Tableau 中的数据聚合"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/calculations_aggregation.htm"
---

# 盒形图、须的范围与基础标记

盒子从第一四分位点延伸到第三四分位点，中线表示中位数。视图中的标记就是输入观测值。

1. 比较维度放到**列**，度量放到**行**。将唯一观测键放到**详细信息**，或取消**分析 → 聚合度量**使用每条记录。

2. 从**分析**窗格把**盒形图**拖到**单元格**可保留现有布局。**智能显示**生成盒形图时可能重新排列字段。

![观测值 · 1.5 倍四分位距 · 全距](./assets/controls.svg)

3. 编辑盒形图。采用 1.5 倍四分位距时，须延伸到 `Q1 − 1.5×IQR` 至 `Q3 + 1.5×IQR` 界限内最远的观测值，界外点为异常值。

4. **数据的最大范围**使须延伸到极值。**隐藏基础标记(异常值除外)**可减少散点遮挡。
