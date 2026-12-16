---
name: tableau-wildcard-union
title: "手动并集与通配符并集"
description: "按名称模式追加文件或工作表中的行，并合并表头不一致的列。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["并集", "通配符", "表名称"]
sources:
  - title: "Tableau · 合并数据"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/union.htm"
  - title: "Tableau · 联接数据"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/joining_tables.htm"
---

# 手动并集与通配符并集

并集在同一连接中纵向追加记录，列名决定值落在哪个字段中。

1. 在**数据源**页双击**新建并集**。将指定表拖入对话框形成固定清单，再单击**应用**。

2. 支持通配符的文件连接可选**通配符(自动)**，在**包括**中输入 `part_*`。子目录结构一致时再勾选**将搜索扩展到子文件夹**。

![匹配的表 · 追加行 · 合并字段](./assets/controls.svg)

3. 用生成的**表名称**或**工作表**追踪记录来源。刷新可纳入新匹配项，在**编辑并集**中调整模式。

4. 异名表头会产生带 Null 空缺的独立列。在网格中选中含义相同的列，从菜单选择**合并不匹配的字段**。
