---
name: word-styleref-headers
title: "用 StyleRef 域生成动态页眉"
description: "提取页面上第一个或最后一个匹配标题，分别显示标题编号和文字。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["StyleRef 域", "动态页眉", "标题 1", "域代码"]
sources:
  - title: "字段代码：StyleRef 字段 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/field-codes-styleref-field"
  - title: "Using Fields in Microsoft Word - a Tutorial in the Intermediate Users' Guide to Microsoft Word"
    url: "https://www.addbalance.com/usersguide/fields.htm"
  - title: "如何在 Word 文档的页眉或页脚中添加章节标题？"
    url: "https://zh-cn.extendoffice.com/documents/word/5449-word-add-chapter-title-to-header.html"
---

# 用 StyleRef 域生成动态页眉

**StyleRef 域**从正文读取指定样式的文字。同一页眉可随章标题变化，无需逐章分节。

1. 按 `⌘⌥1`（`Ctrl+Alt+1`）为各章套用标题 1。双击页眉，选`插入 > 域`（Windows `插入 > 文档部件 > 域`），在**链接和引用**中选 **StyleRef**。

2. 选实际样式名，或按 `⌘F9`（`Ctrl+F9`）插入 `{ STYLEREF "标题 1" }`。默认从打印页顶部往下搜索。

![同一页先出现“2 方法”，再出现“3 结果”](./assets/styleref-headers.svg)

3. 加 `\l`（小写 L）从页底向上找。本页没有匹配时通常沿用前面的标题，之前也没有才向后查找。

4. 若标题带自动编号，可另插带 `\n` 的域提取段落编号。用 `Shift+F9` 切换单个域代码，`F9` 更新结果。
