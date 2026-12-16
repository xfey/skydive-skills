---
name: tableau-spatial-joins
title: "使用相交条件进行空间联接"
description: "在物理层将坐标匹配到多边形，并处理未匹配与多重匹配的点。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["相交", "空间联接", "MAKEPOINT"]
sources:
  - title: "Tableau · 在 Tableau 中联接空间文件"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/maps_spatial_join.htm"
  - title: "Tableau · 联接数据"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/joining_tables.htm"
  - title: "Tableau · 空间函数"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/functions_functions_spatial.htm"
---

# 使用相交条件进行空间联接

空间联接为每对匹配几何生成一行，范围重叠时一个点可能重复出现。

1. 连接空间文件。在**数据源**页双击逻辑表进入物理画布。用**连接 → 添加**接入另一来源，再把表拖入内部。

2. 单击联接图标，一侧选择多边形几何。另一侧若是数值坐标，选**创建联接计算**并输入 `MAKEPOINT([Lat],[Lon])`。

![点 · 相交 · 匹配结果](./assets/controls.svg)

3. 打开 `=` 运算符菜单，选择**相交**。两侧都必须返回空间字段。**内部联接**仅保留匹配项，点在左侧时可用**左联接**保留未匹配点。

4. 点键放到**行**，对区域键做非重复计数，找出匹配多个区域的点。跨重叠区域汇总时可对点键做非重复计数。
