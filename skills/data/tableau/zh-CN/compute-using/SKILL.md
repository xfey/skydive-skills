---
name: tableau-compute-using
title: "计算依据、寻址与分区边界"
description: "追踪标记遍历次序，指定表计算从哪里重新开始。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["特定维度", "所在级别", "重新启动间隔"]
sources:
  - title: "Tableau · 表计算"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/calculations_tablecalculations.htm"
  - title: "Tableau · 表计算类型"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/calculations_tablecalculations_definebasic_runningtotal.htm"
  - title: "Tableau · 自定义表计算"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/calculations_tablecalculations_custom.htm"
---

# 计算依据、寻址与分区边界

寻址确定遍历顺序，分区把标记分成独立的组，每组都有自己的起点。

1. 在度量上选**添加表计算**或**编辑表计算**。**表(横穿)**逐行横向遍历，**表(向下)**逐列纵向遍历。**区**限定在子表中，**单元格**限定到一格。

2. 在**计算依据 → 特定维度**勾选寻址维度，未勾选的维度用于分区。拖动勾选字段确定从外到内的顺序。

![表(横穿) · 表(向下) · 区(横穿)](./assets/controls.svg)

3. 多个字段寻址时，**所在级别**可按外层位置设置断点。**最深**遍历最内层标记。

4. 按季度、月份依次寻址求累计和时，将**重新启动间隔**设为季度，每季从头累加。年份不勾选，按年分区。
