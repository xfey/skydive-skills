---
name: tableau-filter-scope
title: "筛选器的工作表范围与级联列表"
description: "跨工作表共享选择，并限制下级筛选器卡可选的值。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["应用于工作表", "仅相关值", "筛选器卡"]
sources:
  - title: "Tableau · 将筛选器应用于多个工作表"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/filtering_global.htm"
  - title: "Tableau · 筛选数据"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/filtering.htm"
  - title: "Tableau · 跨多个数据源筛选数据"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/filter_across_datasources.htm"
---

# 筛选器的工作表范围与级联列表

作用范围决定筛选器影响哪些工作表，卡菜单决定用户看到哪些选项。

1. 将上下级维度放到**筛选器**，分别选**显示筛选器**。在上级选**应用于工作表 → 选定工作表**并勾选接收表。

2. **使用此数据源的所有项**把选择共享给使用同一主数据源的工作表。**使用相关数据源的所有项**要求跨源字段已关联。

![上级 · 仅相关值 · 选定工作表](./assets/controls.svg)

3. 打开下级卡菜单，选**仅相关值**。列表随本表其他筛选器更新。上级保留**数据库中的所有值**可实现单向级联。

4. 选**上下文中的所有值**可只按上下文筛选器收窄列表。下级筛选器影响的目标表需另行指定。
