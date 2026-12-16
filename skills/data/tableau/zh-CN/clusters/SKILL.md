---
name: tableau-clusters
title: "K 均值群集与保存的组成员"
description: "选择聚类变量和群集数，查看中心并保存成员分配以供复用。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["群集", "K 均值", "重新调整"]
sources:
  - title: "Tableau · 在数据中查找群集"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/clustering.htm"
  - title: "Tableau · 将高级分析应用于视图（分析窗格）"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/environ_workspace_analytics_pane.htm"
---

# K 均值群集与保存的组成员

K 均值按变量空间中邻近的中心分配标记。视图维度决定聚类单位。

1. 生成散点图，把标识符放到**详细信息**。从**分析**窗格拖入**群集**，避免整张表只有一个汇总标记。

2. 在**变量**中增减字段并调整各自的聚合。群集数可设为 2–50，自动选择最多生成 25 个。

![变量 · k = 2 · k = 3](./assets/controls.svg)

3. 右键单击**标记**卡上的群集字段，选**描述群集**。比较中心值、项数和组内变异。度量为空可能产生未群集标记。

4. 将群集字段拖到**数据**窗格保存为组。用**编辑组**重命名群集。数据变化后用**重新调整**重算已保存的成员分配。
