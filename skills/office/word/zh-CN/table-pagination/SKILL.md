---
name: word-table-pagination
title: "重复标题行与表格跨页断行"
description: "在自动分页处重复表头，控制单行或一组表格行能否跨页。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["重复标题行", "表格属性", "允许跨页断行", "与下段同页"]
sources:
  - title: "在 Word 中后续页面上重复表标题 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/repeat-table-header-on-subsequent-pages"
  - title: "设置或更改表格属性 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/office/security-privacy/set-or-change-table-properties"
  - title: "如何防止表格在 Word 中跨页断开？"
    url: "https://zh-cn.extendoffice.com/documents/word/4543-word-keep-table-rows-on-same-page.html"
---

# 重复标题行与表格跨页断行

**重复标题行**复用同一张连续表格的开头几行。**允许跨页断行**决定单行内的内容能否分开。

1. 选首行或从首行开始的连续多行。点`表格布局 > 重复标题行`，或选`表格属性 > 行 > 在各页顶端以标题行形式重复出现`。

2. 在**页面视图**或打印预览中查看。修改原始表头会同步更新各页。表格内的手动分页符会阻止该处自动重复表头。

![自动分页时的表头与数据行](./assets/table-pagination.svg)

3. 选正文行，打开`表格属性 > 行`。取消**允许跨页断行**，放不下的短行将整行移至下页。单行内容超过一页时保留该项。

4. 若一组短行需同页，除最后一行外都设**段落 > 换行和分页 > 与下段同页**。单行的跨页设置无法绑定相邻行。
