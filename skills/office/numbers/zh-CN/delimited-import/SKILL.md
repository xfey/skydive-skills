---
name: numbers-delimited-import
title: "CSV、TSV 分隔符与小数点"
description: "编辑前修正字段拆分、带引号的文本和地区数字格式。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["CSV", "TSV", "调整导入设置", "文本限定符", "语言与地区"]
sources:
  - title: "在 Mac 上将 Excel 或文本文件导入到 Numbers 表格 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan9f3c54bdc/mac"
  - title: "在 Mac 上的 Numbers 表格中为其他语言格式化电子表格 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan3013d2eb5/mac"
  - title: "在 Mac 上的 Numbers 表格中格式化日期、货币等 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan23393f3a/mac"
---

# CSV、TSV 分隔符与小数点

编辑前修正字段拆分、带引号的文本和地区数字格式。

1. 用 Numbers 表格打开文本文件。编辑导入表格之前，点按表格并选取`格式 > 表格 > 调整导入设置 > 分隔`。编辑后无法再调整导入设置。

2. 在**使用以下方式分离值**下为 CSV 选择逗号，为 TSV 选择制表符，或输入自定义分隔符。选中多个分隔符时，任一所选字符均可分列。

3. 将**文本限定符**设为文件所用的引号，让引号中的分隔符留在字段内。连续分隔符代表空单元格时，取消选择**将连续多个分隔符视为一个**。

![原文 → "A,B",12 → CSV · 文本限定符 → "…" → A,B · 12 · 地区 → 12.5 → 12,5](./assets/diagram.svg)

4. 字符乱码时调整**文本编码**，点按**更新表格**。小数逗号数据应按文件实际分隔符分列，常用分号，确保 `12,5` 保持在同一格。

5. 在`文件 > 高级 > 语言与地区`中查看小数及千位分隔惯例。更改地区会影响数字显示。已被错误拆列的字段应重新打开源文件调整。
