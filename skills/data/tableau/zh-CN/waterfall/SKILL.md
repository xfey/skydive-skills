---
name: tableau-waterfall
title: "用汇总计算和甘特条形构建瀑布图"
description: "将每一步定位在累计终点，用甘特条形反向延伸至上一个累计值。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["甘特条形图", "汇总", "瀑布图"]
sources:
  - title: "Tableau · 生成甘特图"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/buildexamples_gantt.htm"
  - title: "Tableau · 快速表计算"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/calculations_tablecalculations_quick.htm"
  - title: "Tableau · 表计算函数"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/functions_functions_tablecalculation.htm"
  - title: "Tableau · 表计算"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/calculations_tablecalculations.htm"
  - title: "Tableau · 更改标记的类型"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/viewparts_marks_marktypes.htm"
---

# 用汇总计算和甘特条形构建瀑布图

瀑布图的每一步对应有序的带符号变化量。当前位置计入本步变化，长度取该变化的相反数。

1. 步骤维度按顺序放到**列**，`SUM([Delta])` 放到**行**，选择**快速表计算 → 汇总**。

2. 单行时将**计算依据**设为**表(横穿)**。有多个组时用**特定维度**，仅勾选步骤进行寻址。

![变化量 · 汇总 · 甘特条形图](./assets/controls.svg)

3. 选择**甘特条形图**，创建 `-SUM([Delta])` 并放到**大小**。例如增加 3 后终点为 8，条形将回伸到 5。

4. 将 `SUM([Delta]) >= 0` 放到**颜色**。保持步骤顺序，按变化量大小排序会改变各步的累计位置。
