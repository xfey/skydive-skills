---
name: tableau-bar-layouts
title: "堆叠、并排与重叠条形图"
description: "在颜色和功能区之间移动分组维度，改变条形的比较基线。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["堆叠标记", "条形", "颜色"]
sources:
  - title: "Tableau · 生成条形图"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/buildexamples_bar.htm"
  - title: "Tableau · 堆叠标记"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/viewparts_marks_stacking.htm"
  - title: "Tableau · 控制标记的外观"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/viewparts_marks_markproperties.htm"
---

# 堆叠、并排与重叠条形图

堆叠条形显示各部分对总量的贡献，并排条形让所有子组从零开始。

1. 离散类别放到**列**，连续度量放到**行**，选择**条形**，将子组放到**颜色**。

2. 选择**分析 → 堆叠标记 → 打开**。正值和负值在零点两侧分别累积。

![堆叠 · 并排 · 关闭堆叠](./assets/controls.svg)

3. 要并排显示，按 `⌘` 拖动（Windows 按 `Ctrl` 拖动），把**颜色**上的子组复制到**列**中类别的右侧。

4. 从**列**移除子组，堆叠设为**关闭**，同位置的标记会相互覆盖。可用不透明度显示被挡条形。**自动**按标记类型决定是否堆叠。
