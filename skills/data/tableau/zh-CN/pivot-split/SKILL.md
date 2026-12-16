---
name: tableau-pivot-split
title: "列转行与字符串拆分"
description: "将重复列转换成名称和值两列，或按分隔符生成新字段。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["行转置为列", "拆分", "自定义拆分"]
sources:
  - title: "Tableau · 对数据进行转置（从列到行）"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/pivot.htm"
  - title: "Tableau · 将一个字段拆分为多个字段"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/split.htm"
---

# 列转行与字符串拆分

转置增加行数，拆分保留原字符串与行数并增加字段。

1. 在支持该操作的文件的**数据源**网格中选中至少两列，从列标题菜单选择**行转置为列**。其余字段会随所选列重复。

2. 重命名**行转置为列字段名称**和**行转置为列字段值**。在其他列上选**将数据添加到行转置为列**可扩展范围，已替换列的引用需重新映射。

![多列 · 行转置为列 · 自定义拆分](./assets/controls.svg)

3. 在字符串列上选**拆分**可自动推断分隔符。**自定义拆分**可指定分隔符、从头或从尾拆分以及输出字段数。

4. 在**数据**窗格中可用**变换 → 自定义拆分**。若连接支持，`SPLIT([Key], '-', -1)` 返回最后一段。
