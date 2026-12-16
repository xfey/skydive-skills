---
name: libreoffice-writer-table-flow
title: "跨页重复表头与断行"
description: "分别控制整表、表头和单行的跨页方式。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Writer", "重复表头", "跨页断行", "文字流"]
sources:
  - title: "Header Rows Repeat Across Pages"
    url: "https://help.libreoffice.org/latest/zh-CN/text/swriter/01/HeadingRowsRepeat.html"
  - title: "Row to Break Across Pages"
    url: "https://help.libreoffice.org/latest/zh-CN/text/swriter/01/RowSplit.html"
  - title: "文字流"
    url: "https://help.libreoffice.org/latest/zh-CN/text/swriter/01/05090300.html"
---

# 跨页重复表头与断行

在表格内单击，打开`表格 > 属性 > 文字流`调整分页和分栏行为。

1. 长表应允许跨页拆分。要求整表同页可能使表格整体移至下一页。

2. 启用**重复表头**，指定开头几行组成表头。修改原表头后各页副本会随之更新。

![首页 · 分页 · 后续页](./assets/writer-table-flow.svg)

3. `表格 > 在不同页面上重复表头`可切换重复状态。拆成独立表格后各表的表头相互独立。

4. `表格 > 跨页断行`允许长行在下一页继续。关闭后可让较短的行保持完整。
