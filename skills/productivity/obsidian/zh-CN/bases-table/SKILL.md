---
name: obsidian-bases-table
title: "数据库表格、排序优先级与分组汇总"
description: "设置列显示与行高，调整多重排序顺序，按组汇总数值。"
app: obsidian
app_name: "Obsidian"
app_version: "1.9+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["数据库", "表格", "分组依据", "汇总…"]
sources:
  - title: "Obsidian 帮助 · 视图"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/Bases/%E8%A7%86%E5%9B%BE.md"
  - title: "Obsidian 帮助 · 表格视图"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/Bases/%E5%B8%83%E5%B1%80/%E8%A1%A8%E6%A0%BC%E8%A7%86%E5%9B%BE.md"
  - title: "Obsidian 帮助 · Bases 简介"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/Bases/Bases%20%E7%AE%80%E4%BB%8B.md"
---

# 数据库表格、排序优先级与分组汇总

表格每行对应一个文件。编辑属性单元格会更新笔记，列的排列方式由视图保存。

1. 启用`设置 > 核心插件 > 数据库`。在视图设置选择**表格**，用**属性**显示字段，拖动表头调整列顺序。多行内容可调整**行高**。

2. 在`排序 > 添加排序`中添加多个字段，拖动手柄决定优先级。首项相同时按次项排序。日期可选**从新到旧**，数字可选**1 → 0**。

![行排序与分组汇总](./assets/bases-table.svg)

3. 新版可在`分组 > 分组依据`选择字段，或右键表头选**使用该属性分组**。用**手动**可单独调整组的顺序。

4. 右键单击列标题并选**汇总…**。全列汇总在底部，分组汇总在各组顶部。结果菜单提供**限制结果数量**和**导出 CSV…**。
