---
name: tableau-zone-visibility
title: "动态区域可见性与工作表切换"
description: "用一个参数和互补的布尔字段切换整张工作表或整个容器。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["使用值控制可见性", "布尔值", "工作表切换"]
sources:
  - title: "Tableau · 使用动态区域可见性"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/dynamic_zone_visibility.htm"
  - title: "Tableau · 创建参数"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/parameters_create.htm"
  - title: "Tableau · 参数动作"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/actions_parameters.htm"
  - title: "Tableau · 设置仪表板大小和布局"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/dashboards_organize_floatingandtiled.htm"
---

# 动态区域可见性与工作表切换

可见性字段必须返回独立于视图的单个布尔值。单个区域可以直接使用布尔参数。

1. 创建字符串参数 `[Mode]`，列表包含 `A`、`B`。创建 `[Mode] = 'A'` 和 `[Mode] = 'B'` 两个计算，分别放到对应工作表的**详细信息**以提供控制字段。

2. 把两表放入同一平铺容器。选首表，在**布局**勾选**使用值控制可见性**并选第一个计算。第二张表指定另一个计算。

![模式 · 选择 A · 选择 B](./assets/controls.svg)

3. 把参数控件放到两个区域外。为真的区域显示，为假的区域释放平铺空间。控制父容器即可同时切换工作表和图例。

4. 按标记切换时选**仪表板 → 动作 → 添加动作 → 更改参数**。传入一个匹配的键，清除选择时保留当前值即可维持所选视图。
