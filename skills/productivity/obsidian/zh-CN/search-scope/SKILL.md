---
name: obsidian-search-scope
title: "全库搜索运算符与文本范围"
description: "限定路径、文件名和标签，再要求关键词出现在同一行、同一块或同一章节。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["搜索", "path:", "section:", "block:", "line:"]
sources:
  - title: "Obsidian 帮助 · 搜索"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E6%90%9C%E7%B4%A2.md"
  - title: "Obsidian 帮助 · 标签"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%BC%96%E8%BE%91%E4%B8%8E%E6%A0%BC%E5%BC%8F%E5%8C%96/%E6%A0%87%E7%AD%BE.md"
---

# 全库搜索运算符与文本范围

空格分隔的词可分散在笔记各处。范围运算符要求它们在更小的单位内同时出现。

1. 启用`设置 > 核心插件 > 搜索`，按 `⇧⌘F`（`Ctrl+Shift+F`）。预先选中文字可自动填入搜索框。用 `"a b"` 匹配连续短语。

2. `file:` 匹配文件名，`path:` 含文件夹，`content:` 搜正文，`tag:#parent` 匹配已索引标签。可组合为 `path:"A/" file:.md -tag:#skip`。

![用文件名筛选后，逐步缩小正文匹配范围](./assets/search-scope.svg)

3. 用括号把两个词放入同一运算符。`line:(a b)` 要求同一行，`line:a line:b` 允许不同行。`block:` 需要解析 Markdown，可能更慢。

4. 大写 `OR` 表示任选，`-` 表示排除，如 `(tag:#a OR tag:#b) -path:"old/"`。在**搜索设置**启用**说明搜索含义**查看分组含义。
