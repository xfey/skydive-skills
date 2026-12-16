---
name: tableau-top-condition
title: "通配符、条件与参数化前 N 个筛选器"
description: "匹配文本、检验聚合条件，并用参数改变排名入选的维度成员数。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["前 N 个", "通配符", "条件", "上下文"]
sources:
  - title: "Tableau · 筛选数据"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/filtering.htm"
  - title: "Tableau · 为“前 N 个”和“其他”创建集"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/sortgroup_sets_topn.htm"
  - title: "Tableau · 使用上下文筛选器改善性能"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/filtering_context.htm"
  - title: "Tableau · 创建参数"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/parameters_create.htm"
---

# 通配符、条件与参数化前 N 个筛选器

维度筛选器决定保留哪些成员。不同选项卡的条件会共同生效，固定勾选范围可能排除新达标的成员。

1. 将字符串维度拖到**筛选器**。**常规**用于指定成员清单，**通配符**按开头、结尾或包含文本动态匹配。

2. 在**条件**中按字段设置聚合阈值，或输入 `COUNTD([Key]) >= 2` 等布尔公式逐个检验成员。

![通配符 · 条件 · 前 N 个](./assets/controls.svg)

3. 在**前**选项卡选**按字段**，指定前或后、度量及聚合。用最小值为 1 的整数参数 `[N]` 替代固定个数。

4. 选择**显示参数**。要在所选范围内排名，在单独的范围筛选器上选**添加到上下文**。按排名度量排序维度可控制显示次序。
