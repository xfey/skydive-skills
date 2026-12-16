---
name: obsidian-bases-embeds
title: "数据库文件、命名视图与内嵌定义"
description: "创建可复用的 .base 文件，或把 YAML 视图定义保存在 Markdown 笔记内。"
app: obsidian
app_name: "Obsidian"
app_version: "1.9+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["数据库", ".base", "新建数据库并插入", "添加视图"]
sources:
  - title: "Obsidian 帮助 · 创建 Base"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/Bases/%E5%88%9B%E5%BB%BA%20Base.md"
  - title: "Obsidian 帮助 · Bases 语法"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/Bases/Bases%20%E8%AF%AD%E6%B3%95.md"
  - title: "Obsidian 帮助 · 视图"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/Bases/%E8%A7%86%E5%9B%BE.md"
---

# 数据库文件、命名视图与内嵌定义

**数据库**保存视图定义。每行对应一个仓库文件，可编辑的笔记属性仍保存在 Markdown 文件里。

1. 在 1.9 及以上版本启用`设置 > 核心插件 > 数据库`。按 `⌘P`（`Ctrl+P`）执行**新建数据库**在当前文件旁创建，或用**新建数据库并插入**同时嵌入。

2. 点视图名，选**添加视图**。拖动视图调整顺序。`![[File.base]]` 默认打开首个视图，`![[File.base#视图名]]` 则指定视图。

![数据库定义保存在哪里](./assets/bases-embeds.svg)

3. 要在笔记内定义数据库，插入语言为 `base` 的围栏代码块。块内可使用以下最简 YAML，保留缩进。

```base
views:
  - type: table
    name: A
```

4. 筛选器中的 `this.file` 在嵌入时指宿主笔记，单独打开时指数据库文件，在侧栏中指当前活动文件。
