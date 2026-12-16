---
name: libreoffice-calc-csv-import
title: "CSV 编码与固定列宽导入"
description: "在 Calc 转换数据前设置字符编码、切分边界和列类型。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "CSV", "字符集", "列宽固定"]
sources:
  - title: "导入与导出 CSV 文件"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/csv_files.html"
  - title: "文本分列"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/text2columns.html"
---

# CSV 编码与固定列宽导入

用`文件 > 打开`及文本 CSV 筛选器打开文件。导入预览会随编码和字段设置变化。

1. 按源文件选择**字符集**，常见为 UTF-8。语言设置决定小数分隔符和日期的解释方式。

2. 分隔文本需指定分隔符和字符串定界符。引号内的分隔符保留在原字段中。

![解码 · 切分 · 文本](./assets/calc-csv-import.svg)

3. 选**列宽固定**时，单击预览标尺添加分界线，拖动调位置，双击移除。

4. 在预览中选列并设为**文本**以保留前导零。已有单列数据可用`数据 > 文本分列`，右侧应留出空间。
