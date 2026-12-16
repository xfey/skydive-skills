---
name: obsidian-embedded-query
title: "嵌入查询块与复用搜索结果"
description: "在笔记内显示动态搜索结果，将表达式收藏为书签，或复制固定结果列表。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["搜索", "query", "复制搜索结果", "收藏当前搜索"]
sources:
  - title: "Obsidian 帮助 · 搜索"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E6%90%9C%E7%B4%A2.md"
  - title: "Obsidian 帮助 · 书签"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E4%B9%A6%E7%AD%BE.md"
---

# 嵌入查询块与复用搜索结果

同一条全库查询可嵌入正文、保存在侧栏或复制到剪贴板。只有复制结果是固定的。

1. 启用`设置 > 核心插件 > 搜索`。按 `⇧⌘F`（`Ctrl+Shift+F`）试查。用**显示更多上下文**展开上下文，或用**折叠搜索结果**只看文件名。

2. 在笔记中输入三个反引号并紧接 `query`。另起一行输入查询，再用三个反引号结束。

```query
tag:#parent -path:"archive/"
```

![一条搜索表达式的三种去向](./assets/embedded-query.svg)

3. 按 `⌘E`（`Ctrl+E`）切到阅读视图查看结果。回到编辑视图修改表达式。搜索语法使用 `query`，数据库定义使用 `base`。

4. 要建立侧栏入口，在**核心插件**启用**书签**并选**收藏当前搜索**。要保存当前结果，点数量旁的菜单选**复制搜索结果**。
