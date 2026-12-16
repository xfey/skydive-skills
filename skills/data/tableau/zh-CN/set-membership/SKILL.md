---
name: tableau-set-membership
title: "固定集、计算集与集控件"
description: "捕获所选成员、按条件重算成员资格，或提供可编辑的集控件。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["集", "集内/外", "显示集", "前 N 个"]
sources:
  - title: "Tableau · 创建集"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/sortgroup_sets_create.htm"
  - title: "Tableau · 为“前 N 个”和“其他”创建集"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/sortgroup_sets_topn.htm"
---

# 固定集、计算集与集控件

集提供布尔成员判断。将集放到**颜色**可同时保留集内、集外两组。

1. 选中标记，在工具提示工具栏选**创建集**生成固定集。选中的组合会一直保留，直至编辑成员。

2. 创建计算集时右键单击单个维度，选**创建 → 集**。在**常规**选**使用全部**，再到**条件**或**前**指定随数据重算的规则。

![固定集 · 计算集 · 集控件](./assets/controls.svg)

3. 在功能区选择**在集内/外显示**分为两类，或选**显示集内的成员**列出入选值。将集放到**筛选器**可限定视图。

4. 只有动态集支持集控件。先在工作表或其计算中使用该集，再在**数据**窗格右键单击集并选**显示集**。卡菜单可选单选或多选。
