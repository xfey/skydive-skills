---
name: obsidian-search-tasks-properties
title: "任务状态、属性查询与正则表达式"
description: "搜索任务块和 YAML 值，区分属性缺失与空值，使用正则表达式匹配。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["搜索", "task-todo:", "task-done:", "regex", "YAML"]
sources:
  - title: "Obsidian 帮助 · 搜索"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E6%90%9C%E7%B4%A2.md"
  - title: "Obsidian 帮助 · 属性"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%BC%96%E8%BE%91%E4%B8%8E%E6%A0%BC%E5%BC%8F%E5%8C%96/%E5%B1%9E%E6%80%A7.md"
  - title: "Obsidian 帮助 · 基本格式语法"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%BC%96%E8%BE%91%E4%B8%8E%E6%A0%BC%E5%BC%8F%E5%8C%96/%E5%9F%BA%E6%9C%AC%E6%A0%BC%E5%BC%8F%E8%AF%AD%E6%B3%95.md"
---

# 任务状态、属性查询与正则表达式

任务运算符检查 Markdown 复选框，方括号表达式检查文件级属性。

1. 启用`设置 > 核心插件 > 搜索`。按 `⇧⌘F`（`Ctrl+Shift+F`）。`task:词` 查所有状态，`task-todo:词` 查未完成项，`task-done:词` 查已完成项。

2. `[key]` 查存在，`-[key]` 查缺失，`[key:value]` 限定值。`[state:A OR B] task-todo:(a b)` 同时限定文件属性与任务内容。

![属性存在性与空值](./assets/search-tasks-properties.svg)

3. `[key:null]` 要求键存在且未赋值。空字符串 `""` 和空列表 `[]` 都有存储值，不符合该条件。

4. 用斜杠包围 JavaScript 正则表达式。`file:/^\d{4}-\d{2}-\d{2}/` 匹配日期前缀。可开启**区分大小写**，或逐词使用 `match-case:ABC`、`ignore-case:abc`。
