---
name: word-text-table-conversion
title: "文本与表格转换及多关键字排序"
description: "按分隔符将段落拆成表格列，按数据类型整行排序，再转换回分隔文本。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["文本转换成表格", "排序", "标题行", "表格转换成文本"]
sources:
  - title: "将文本转换成表格或将表格转换成文本 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/convert-text-to-a-table-or-a-table-to-text"
  - title: "对表格内容排序 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/sort-the-contents-of-a-table"
---

# 文本与表格转换及多关键字排序

转换时段落标记划分行，指定的分隔符划分列。**排序**按所选列的值决定行顺序。

1. 按 `⌘8`（`Ctrl+Shift+8`）显示 ¶。三列数据每行用两个制表符，中间空单元格用连续两个制表符保留。文字里的逗号可原样保留。

2. 选中各行，点`插入 > 表格 > 文本转换成表格`。在**文字分隔位置**选**制表符**，核对推算的列数，再选自动调整方式。

![制表符分列，段落标记分行](./assets/text-table-conversion.svg)

3. 选整表，点`表格布局 > 排序`。勾选**有标题行**排除表头。设**主要关键字**，类型选**数字**、**日期**或**拼音**等，再设次要和第三关键字处理同值行。

4. 保留整行选区，让相邻单元格随关键字一起移动。转回文本时用`表格布局 > 转换为文本`指定输出分隔符。
