---
name: tableau-source-filter-scope
title: "关系模型中的数据源筛选范围"
description: "在工作表筛选前，选择仅约束单表或同时约束相关表。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["数据源筛选器", "范围", "逻辑表"]
sources:
  - title: "Tableau · 筛选数据源中的数据"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/filtering_datasource.htm"
  - title: "Tableau · 关联您的数据"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/relate_tables.htm"
  - title: "Tableau · 提取数据"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/extracting_data.htm"
---

# 关系模型中的数据源筛选范围

数据源筛选器影响使用该源的工作表，其范围还决定限制在模型中传播多远。

1. 在**数据源**页选**筛选器 → 添加**。也可在工作表的**数据**窗格右键单击数据源，选**编辑数据源筛选器**。

2. 单击**添加**，展开逻辑表选择字段。指定允许的值或范围，再设**范围**。

![逻辑模型 · 单表 · 相关表](./assets/controls.svg)

3. 只选表名时仅限制该逻辑表的输入。选表及所有相关表时，筛选条件通过关系传播。

4. 引用多个表的计算必须使用较广范围。若要限制写入本地文件的行，在支持时用**数据提取 → 编辑 → 筛选器**。
