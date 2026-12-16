---
name: tableau-physical-joins
title: "物理联接与行数膨胀"
description: "按未匹配键的保留规则选择联接类型，预判聚合前的记录数。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["联接子句", "内部联接", "左联接", "右联接", "完全外部联接"]
sources:
  - title: "Tableau · 联接数据"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/joining_tables.htm"
  - title: "Tableau · 关系与联接有何不同"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/datasource_relationships_learnmorepage.htm"
---

# 物理联接与行数膨胀

同一逻辑表内的物理表先联接成固定的行集，工作表再进行聚合。

1. 在**数据源**页双击逻辑表，将另一张表拖入内部，单击联接图标。跨库时先选**连接 → 添加**。

2. 选取类型兼容的字段和运算符。多条子句需同时成立，等值联接通常不会匹配两个 Null 键。

![内部联接 · 左联接 · 右联接 · 完全外部联接](./assets/controls.svg)

3. **内部联接**只保留匹配对。**左联接**或**右联接**还保留相应一侧未匹配的行。**完全外部联接**保留两侧，缺失字段填 Null。

4. 同一键左侧出现两次、右侧出现三次，就会生成六行。需要分别保留两表原有总量时可改用逻辑关系。
