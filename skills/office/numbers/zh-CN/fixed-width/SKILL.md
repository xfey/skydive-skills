---
name: numbers-fixed-width
title: "固定宽度分栏与文本导出"
description: "按字符数设置分栏位置，决定如何将多个表格输出为文本文件。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["固定宽度", "文本编码", "CSV", "TSV"]
sources:
  - title: "在 Mac 上将 Excel 或文本文件导入到 Numbers 表格 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan9f3c54bdc/mac"
  - title: "在 Mac 上的 Numbers 表格中导出为其他文件格式 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan3b922d4ad/mac"
---

# 固定宽度分栏与文本导出

按字符数设置分栏位置，决定如何将多个表格输出为文本文件。

1. 将固定宽度文本文件拖到 Numbers 表格图标上。编辑前选择表格，打开`格式 > 表格 > 调整导入设置 > 固定宽度`。

2. 拖移列地址栏中的蓝色箭头设置字符数。在第 3 个字符后分栏，会将 `ABC12345` 分为 `ABC` 和 `12345`。

3. 点按地址栏可添加分栏位置。向上拖出箭头可合并相邻字段。处理非 ASCII 字符时先设置**文本编码**。

![输入 → ABC12345 → 8 个字符 · 分栏 → ABC · 12345 → 3 + 5 · 导出 → CSV · TSV → 值](./assets/diagram.svg)

4. 若每条记录应占一列，选择**转置行与列**，再点按**更新表格**。开始编辑后若要重新分栏，需重新打开文件。

5. 用`文件 > 导出为 > CSV`或 **TSV** 输出分隔值。可逐表导出或合并输出，设置**包括表格名称**，在**高级选项**中选择编码。
