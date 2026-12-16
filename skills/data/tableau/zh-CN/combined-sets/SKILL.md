---
name: tableau-combined-sets
title: "合并集与有方向的差集"
description: "合并同一维度的两个集，区分共同成员与两个方向的剩余成员。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["合并集", "交集", "并集", "差集"]
sources:
  - title: "Tableau · 创建集"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/sortgroup_sets_create.htm"
  - title: "Tableau · 集动作"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/actions_sets.htm"
---

# 合并集与有方向的差集

合并集随输入集变化，结果可用于着色、筛选或布尔计算。

1. 在**数据**窗格按 `⌘` 单击（Windows 按 `Ctrl` 单击）选中基于同一维度的两个集，右键选**创建合并集**。

2. **两个集中的所有成员**取并集，重叠成员只出现一次。**两个集中的共享成员**只取交集。

![并集 · 交集 · 仅 A · 仅 B](./assets/controls.svg)

3. 用**排除共享成员**并指定保留哪一侧。反转顺序会把 `A − B` 变成 `B − A`。

4. 将合并集按集内/外模式放到**颜色**。通过集控件或动作改变输入，即可在保留补集的同时比较成员变化。
