---
name: word-excel-mail-merge
title: "Excel 数据源邮件合并与收件人规则"
description: "连接工作表，筛选收件人，用条件插入文字并生成逐条合并的结果。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["邮件合并", "选择收件人", "如果则否则", "完成并合并"]
sources:
  - title: "在 Word 中使用 Excel 电子表格进行邮件合并 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/mail-merge-using-an-excel-spreadsheet"
  - title: "在 Word 中对批量电子邮件、信件、标签和信封使用邮件合并 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/use-mail-merge-for-bulk-email-letters-labels-and-envelopes"
  - title: "设置邮件合并规则 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/set-the-rules-for-a-mail-merge"
---

# Excel 数据源邮件合并与收件人规则

邮件合并主文档保存版式与域定义。工作表中每个选中的数据行提供一条记录。

1. 首行放不重复的列标题，以下每行一条记录。带前导零的编码在 Excel 中按文本存储。连接前保存工作簿。

2. 选`邮件 > 开始邮件合并 > 信函`，再选`选择收件人 > 使用现有列表`。指定工作簿及工作表。Windows 用**编辑收件人列表**，Mac 用**筛选收件人**限定行。

![两类规则的作用范围](./assets/excel-mail-merge.svg)

3. 用**插入合并域**放入各项值。条件文字处选`规则 > 如果…那么…否则`，设域名、比较条件和两种输出。**跳过记录条件**会跳过整条符合条件的记录。

4. 用**预览结果**旁的箭头逐条切换。选`完成并合并 > 编辑单个文档`，指定全部、当前或记录范围。以后要再合并时修改主文档。
