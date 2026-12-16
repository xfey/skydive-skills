---
name: obsidian-bases-kanban
title: "数据库看板分列与属性更新"
description: "按属性将文件分列，拖动卡片更新笔记值，并识别只读分组字段。"
app: obsidian
app_name: "Obsidian"
app_version: "1.14+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["数据库", "看板", "分组依据", "列宽"]
sources:
  - title: "Obsidian 帮助 · 看板视图"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/Bases/%E5%B8%83%E5%B1%80/%E7%9C%8B%E6%9D%BF%E8%A7%86%E5%9B%BE.md"
  - title: "Obsidian 帮助 · 视图"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/Bases/%E8%A7%86%E5%9B%BE.md"
---

# 数据库看板分列与属性更新

Obsidian 1.14 起，**数据库**内置看板布局，每列对应分组属性的一个值。

1. 启用`设置 > 核心插件 > 数据库`。在视图菜单选**添加视图**，将**布局**设为**看板**。可在视图设置调整**列宽**。

2. 在`分组 > 分组依据`选择可编辑的笔记属性。未填写的文件进入**无**列。点击列标题的 + 可创建带该值的笔记。

![拖放卡片会写入目标列的值](./assets/bases-kanban.svg)

3. 跨列拖动 Markdown 卡片可更新该属性。按 `file.folder` 分组时会实际移动文件。按公式或其他文件属性分组时不能移动卡片。

4. 拖动列标题可手动排序。在**分组**中将**手动**改回自动排序即可恢复所有组。
