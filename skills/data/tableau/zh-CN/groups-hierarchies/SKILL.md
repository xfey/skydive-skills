---
name: tableau-groups-hierarchies
title: "成员分组与分层结构下钻"
description: "把选定成员合并为新类别，或将多个字段组织成可逐层展开的结构。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["组", "分层结构", "下钻"]
sources:
  - title: "Tableau · 对数据进行分组"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/sortgroup_groups_creating.htm"
  - title: "Tableau · 创建分层结构"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/qs_hierarchies.htm"
  - title: "Tableau · 在“数据”窗格中组织和自定义字段"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/datafields_dwfeatures.htm"
  - title: "Tableau · 关于“标记”卡"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/buildmanual_shelves.htm"
---

# 成员分组与分层结构下钻

组生成派生维度，分层结构把现有字段组织成可在视图中展开的层级。

1. 右键单击维度并选**创建 → 组**。选中成员后点**分组**并重命名。**包括其他**把未分组成员归为一类。

2. 通过**编辑组**移动成员，或用**取消分组**拆开组。新字段放到**颜色**，原字段留在**详细信息**。

![成员 · 组 · 分层结构](./assets/controls.svg)

3. 在**数据**窗格中把细粒度字段拖到粗粒度字段上，命名分层结构。按从粗到细拖动各级，可将组放在原维度之上。

4. 把上层放到**行**。按 `+` 增加下一级，按 `−` 收起。展开层级通常会同时展开所有成员。
