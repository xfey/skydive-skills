---
name: word-multilevel-headings
title: "多级列表与标题样式绑定"
description: "把各级标题样式绑定到同一个列表，用级别占位符组合编号并设置重新起算条件。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["多级列表", "将级别链接到样式", "重新开始列表", "标题编号"]
sources:
  - title: "对标题编号 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/number-your-headings"
  - title: "How to create numbered headings or outline numbering in Word 2007 and Word 2010 | ShaunaKelly.com"
    url: "https://shaunakelly.com/word/numbering/numbering20072010.html"
  - title: "定义新的项目符号、编号和多级列表 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/define-new-bullets-numbers-and-multilevel-lists"
---

# 多级列表与标题样式绑定

**多级列表**负责计数，标题样式决定每个段落属于哪一级。

1. 光标放入标题 1，选`开始 > 多级列表 > 定义新的多级列表`。用展开箭头（Windows 点**更多**）显示完整选项。

2. 选级别 1，在**将级别链接到样式**中选“标题 1”，再选编号样式。在同一窗口依次绑定“标题 2”和“标题 3”。

![一个列表内的级别与样式](./assets/multilevel-headings.svg)

3. 在第 2 级的**输入编号的格式**框中，把光标放在本级编号前，用**包含的级别编号来自 > 级别 1**插入上级编号。只在两块灰色占位符之间键入句点。

4. 第 2 级勾选**重新开始列表的间隔**并选级别 1。第 3 级依次引用级别 1、2，遇级别 2 重新开始。手输的数字不会递增。

5. 将**编号之后**设为制表符，令**制表位添加位置**等于**文本缩进位置**，换行后文字就与首行文字对齐。
