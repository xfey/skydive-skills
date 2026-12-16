---
name: word-custom-toc
title: "自定义目录与样式级别映射"
description: "把源样式映射到目录级别，设置生成条目的格式并选择更新范围。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["自定义目录", "目录级别", "显示级别", "制表符前导符"]
sources:
  - title: "插入目录 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/training/insert-a-table-of-contents"
  - title: "在 Word 中设置目录格式或自定义 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/format-or-customize-a-table-of-contents-in-word"
  - title: "Complex Documents - Microsoft Word Intermediate User's Guide - Table of Contents - Table of Authorities - Cross-References"
    url: "https://www.addbalance.com/usersguide/complex_documents.htm"
---

# 自定义目录与样式级别映射

自动**目录**读取标题或指定的源样式。**目录 1**、**目录 2** 等样式控制输出外观。

1. 正文按 `⌘⌥1/2/3`（`Ctrl+Alt+1/2/3`）套用标题 1 至 3。选`引用 > 目录 > 自定义目录`（Mac 也可选`插入 > 索引和目录`）。

2. 用**显示级别**控制标题深度。在**选项**中为其他源样式填入目录级别。清空不需要的映射。若只取指定样式，还可取消**大纲级别**。

![源样式、目录级别和输出样式](./assets/custom-toc.svg)

3. 勾选**页码右对齐**并选**制表符前导符**。将**格式**设为**来自模板**，点**修改**，分别调整各级目录样式的缩进、字体和间距。

4. 在目录内按 `F9`。仅重新分页时选**只更新页码**。标题增删或改名时选**更新整个目录**，重建会覆盖手工改写的目录文字。
