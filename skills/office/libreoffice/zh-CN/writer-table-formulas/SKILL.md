---
name: libreoffice-writer-table-formulas
title: "Writer 表格公式与单元格引用"
description: "用尖括号引用单元格，在同一表格或不同表格间运算。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Writer", "表格", "公式栏", "SUM"]
sources:
  - title: "计算表格中的单元格总计"
    url: "https://help.libreoffice.org/latest/zh-CN/text/swriter/guide/calculate_intable.html"
  - title: "跨表格计算"
    url: "https://help.libreoffice.org/latest/zh-CN/text/swriter/guide/calculate_multitable.html"
  - title: "用于 LibreOffice Writer 的快捷键"
    url: "https://help.libreoffice.org/latest/zh-CN/text/swriter/04/01020000.html"
---

# Writer 表格公式与单元格引用

在结果单元格内按 `F2` 或输入 `=`，调出 Writer 公式栏。

1. 拖过源单元格即可插入区域。`=sum <A1:A4>` 将 A 列前四项相加。

2. 单个地址也要用尖括号，如 `=<B2>*<C2>`。结果单元格应位于输入区域之外。

![输入 · 公式 · 结果](./assets/writer-table-formulas.svg)

3. 输入公式时点击另一个表格中的单元格即可跨表引用。`<Table1.A1>` 中点号前是表格名称。

4. 按回车显示结果。用 `F2` 重新编辑，按 `Shift+F9` 重算表格。
