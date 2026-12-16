---
name: excel-text-columns-flash-fill
title: "分列与快速填充：分隔符、列类型和示例模式"
description: "用分列向导控制分隔符和列类型，再通过相邻示例提取或重排字段。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [分列, 快速填充, 分隔符号, 前导零]
sources:
  - title: "使用“文本分列向导”将文本拆分为不同的列 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/get-started/split-text-into-different-columns-with-the-convert-text-to-columns-wizard"
  - title: "使用 Excel 中的“快速填充” | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/using-flash-fill-in-excel"
  - title: "Text to Columns in Excel - Complete Tutorial"
    url: "https://www.excel-easy.com/examples/text-to-columns.html"
  - title: "Flash Fill in Excel - Complete Tutorial"
    url: "https://www.excel-easy.com/examples/flash-fill.html"
---

# 分列与快速填充：分隔符、列类型和示例模式

**分列** 按分隔符或固定宽度拆分，**快速填充** 按示例推断规律。以 A2:A100 中的 `AA|0012|X` 为例，留空 B:E，以便保留原文。

1. 选中 A2:A100，点 `数据 > 分列 > 分隔符号 > 下一步`。

2. 清除其他分隔符，勾选 **其他**，输入 `|`。取消 **连续分隔符号视为单个处理**，保留缺失字段的位置。
3. 点 **下一步**，选中预览中第二列，列数据格式选 **文本**，**目标区域** 设为 `$B$2`。点 **完成**。

![C 列保留文本，展示码交换字段顺序](./assets/text-columns-flash-fill.svg)

4. E2 输入 `0012-AA`。按第 3 行数据在 E3 再给一个示例。选 E4，点 `数据 > 快速填充`（Mac 用 Control+E，Windows 用 Ctrl+E）。

5. 检查编号缺失的行。快速填充生成固定值。若需联动，用 `=IF(C2="","",C2&"-"&B2)`。
