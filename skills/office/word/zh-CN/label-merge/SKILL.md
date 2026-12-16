---
name: word-label-merge
title: "邮件合并标签网格与下一条记录规则"
description: "从首格同步整页标签版式，用下一条记录规则逐格切换数据行。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["标签", "更新标签", "下一条记录", "邮件合并"]
sources:
  - title: "打印邮寄列表的标签 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/training/print-labels-for-your-mailing-list"
  - title: "设置邮件合并规则 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/set-the-rules-for-a-mail-merge"
---

# 邮件合并标签网格与下一条记录规则

**标签**合并以表格排版。首格读取当前记录，后续格需在数据前加入**下一条记录**域。

1. 选`邮件 > 开始邮件合并 > 标签`。按纸张选**标签供应商**和**产品编号**，或在**新建标签**中设置间距、边距与行数。

2. 通过**选择收件人**连接工作表。用`表格布局 > 查看网格线`显示各格。只在第一格用**插入合并域**放入字段，设置换行和段间距。

![从第二格起每格前进一条记录](./assets/label-merge.svg)

3. 点**更新标签**将首格同步到其余格。第一格不跳转，后续每格开头只放一个 `«下一条记录»`，可从**规则**补入。重复放置会跳过一行。

4. 打开**预览结果**查看相邻记录。修改第一格后，再次**更新标签**才**完成并合并**。同步会覆盖其他格的单独修改。
