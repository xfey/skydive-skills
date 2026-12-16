---
name: tableau-quick-table-calcs
title: "快速表计算与从属比较"
description: "就地转换度量，再对累计结果应用第二层表计算。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["汇总", "总额百分比", "差异"]
sources:
  - title: "Tableau · 快速表计算"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/calculations_tablecalculations_quick.htm"
  - title: "Tableau · 表计算类型"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/calculations_tablecalculations_definebasic_runningtotal.htm"
  - title: "Tableau · 表计算"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/calculations_tablecalculations.htm"
---

# 快速表计算与从属比较

快速表计算处理视图中的聚合值，胶囊上的三角形表示已应用表计算。

1. 按 `⌘` 拖动（Windows 按 `Ctrl` 拖动）复制并保留原度量。在副本选**快速表计算 → 汇总**。

2. 打开**编辑表计算**，选择求和。时间按行横排时选**计算依据 → 表(横穿)**。改变排序也会改变累积顺序。

![输入 · 汇总 · 差异](./assets/controls.svg)

3. 选**差异**并在**相对于**指定上一个或第一个值作为基线。**总额百分比**以分区总额为分母。

4. 要比较累计值，保留**汇总**并勾选**添加从属计算**，将**从属计算类型**设为相对上一个结果的**百分比差异**。选**清除表计算**恢复底层聚合。
