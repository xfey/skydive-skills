---
name: tableau-replace-source
title: "替换数据源与修复字段引用"
description: "将工作表指向新数据源，重新映射改名字段并保留视图布局。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["替换数据源", "替换引用", "无效字段"]
sources:
  - title: "Tableau · 替换数据源"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/connect_basic_replace.htm"
  - title: "Tableau · 编辑数据源"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/howto_connect.htm"
  - title: "Tableau · 混合您的数据"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/multiple_connections.htm"
---

# 替换数据源与修复字段引用

替换数据源会重定向工作表的字段引用。编辑连接则改变现有源的连接位置。

1. 选**数据 → 新建数据源**连接替代源，返回至少使用了一个旧源字段的工作表。

2. 打开**数据 → 替换数据源**，指定**当前**与**替换**。若仅改一张表，勾选**仅替换当前工作表**。

![当前 · 替换 · 替换引用](./assets/controls.svg)

3. **数据**窗格中的红色感叹号表示字段引用失效。右键单击该字段，选**替换引用**并指定新字段。

4. 除了名称，还要匹配类型和粒度。时间戳映射为日期会丢失日内信息。关闭旧源前检查依赖该字段的计算与筛选器。
