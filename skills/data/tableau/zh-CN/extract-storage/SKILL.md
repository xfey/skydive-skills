---
name: tableau-extract-storage
title: "实时查询、数据提取筛选器与聚合"
description: "控制本地 Hyper 数据提取保留的行和详细级别。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["实时", "数据提取", "Hyper", "聚合"]
sources:
  - title: "Tableau · 提取数据"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/extracting_data.htm"
  - title: "Tableau · 筛选数据源中的数据"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/filtering_datasource.htm"
  - title: "Tableau · 刷新数据提取"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/extracting_refresh.htm"
---

# 实时查询、数据提取筛选器与聚合

**实时**连接向源发出查询。**数据提取**从快照读取，刷新时更新快照内容。

1. 在**数据源**页选**数据提取 → 编辑**。**数据存储**选**逻辑表**才能使用提取筛选与聚合。**物理表**对联接要求更严，也会禁用这些选项。

2. 在**筛选器**中添加条件，将不需要的行排除在提取文件之外。单基表模型的提取筛选器会影响相关表，多事实模型的提取筛选器仅作用于各自的逻辑表。

![实时 · 数据提取筛选器 · 聚合](./assets/controls.svg)

3. **聚合可视维度的数据**会合并同组记录，**日期汇总**可进一步降低粒度。聚合前隐藏不用的唯一标识，避免每行单独成组。

4. 选**保存设置**，打开工作表并按提示保存 `.hyper` 文件。增量刷新或逐行分析时应关闭聚合。
