---
name: word-captions-figures
title: "题注序列与图表目录"
description: "分开维护图、表编号，引用章节号并按标签更新图表目录。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["题注", "SEQ", "图表目录", "章节号"]
sources:
  - title: "在 Word 中添加、删除标题或设置其格式 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/add-format-or-delete-captions-in-word"
  - title: "插入图表目录 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/insert-a-table-of-figures"
---

# 题注序列与图表目录

**插入题注**为所选标签创建 SEQ 域。**题注**段落样式单独控制外观。

1. 选对象后点`引用 > 插入题注`（Mac 也可用`插入 > 题注`）。选**标签**或**新建标签**，在**位置**指定上方或下方，编号后补说明。

2. 若要生成 `2-1`，先用链接到标题 1 的多级列表编章号。在**编号**中勾选**包含章节号**，选章节起始样式和分隔符。

![每种标签分别计数](./assets/captions-figures.svg)

3. 将题注放在正文中，编号顺序更容易控制。嵌入式图片下方有题注时，在图片所在段设置**与下段同页**。

4. 移动对象后按 `⌘A`（`Ctrl+A`）再按 `F9`。用`引用 > 插入图表目录`，每次选一种**题注标签**。题注内容改变后选**更新整个目录**。
