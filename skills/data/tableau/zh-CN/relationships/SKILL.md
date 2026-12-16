---
name: tableau-relationships
title: "逻辑表关系与性能选项"
description: "在保留各表粒度的同时设置关联键，分别指定两端的唯一性与匹配情况。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["关系", "基数", "引用完整性"]
sources:
  - title: "Tableau · 关联您的数据"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/relate_tables.htm"
  - title: "Tableau · 使用性能选项优化关系"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/datasource_relationships_perfoptions.htm"
  - title: "Tableau · Tableau 数据模型"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/datasource_datamodel.htm"
---

# 逻辑表关系与性能选项

逻辑表之间的曲线表示关系。Tableau 根据视图用到的字段决定如何联接与聚合。

1. 在**数据源**页将另一张表拖到首表旁。单击连线编辑字段对和运算符，复合键需添加多对字段。

2. 展开**性能选项**。只有完整键唯一的一侧才能将**基数**设为**一**，允许重复的一侧选**多**。

![唯一键 · 重复键 · 查询粒度](./assets/controls.svg)

3. 分别设置两个方向的**引用完整性**。**所有记录匹配**表示每个键都能在对侧找到记录，误设可能丢失未匹配的行。

4. 不确定时两端都保留**多**和**某些记录匹配**。双击逻辑表可查看内部的物理联接。
