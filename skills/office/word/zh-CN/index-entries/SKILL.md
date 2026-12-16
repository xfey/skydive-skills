---
name: word-index-entries
title: "标记索引项、XE 域与索引编排"
description: "标记术语、次索引项和页码范围，生成排序并合并重复页码的索引。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["标记索引项", "XE 域", "索引", "次索引项"]
sources:
  - title: "在 Word 中创建和更新索引 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/create-and-update-an-index"
  - title: "Word 中的域代码列表 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/list-of-field-codes-in-word"
---

# 标记索引项、XE 域与索引编排

**索引**汇集隐藏的 XE 域。同一页上的相同标记只生成一个页码。

1. 选中术语，点`引用 > 标记索引项`（Windows `Alt+Shift+X`）。修改**主索引项**统一用语，再填**次索引项**形成层级。

2. 用**标记**只记当前一处，**全部标记**处理全文匹配文字。连续多页用`插入 > 书签`标记范围，再在标记窗口选**页码范围**和该书签。

![INDEX 域如何合并标记](./assets/index-entries.svg)

3. 按 `⌘8`（`Ctrl+Shift+8`）显示编辑标记，检查或整段删除 XE 域。生成页码前隐藏这些代码，避免显示宽度改变分页。

4. 选`引用 > 插入索引`（Mac 也可用`插入 > 索引和目录 > 索引`）。设置栏数、缩进和前导符。改标记后点入索引按 `F9`。
