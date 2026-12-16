---
name: excel-split-clean-rejoin-tags
title: "TEXTSPLIT 与 TEXTJOIN：混合分隔符拆分、去重和合并"
description: "统一中英文分隔符，纵向拆分并清除空格，再按首次出现顺序合并不重复项。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [TEXTSPLIT, TEXTJOIN, SUBSTITUTE, UNIQUE, 标签清洗]
sources:
  - title: "TEXTSPLIT 函数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/functions/textsplit-function"
  - title: "TEXTJOIN 函数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/functions/textjoin-function"
  - title: "Excel TEXTJOIN 函数 - 懒人Excel"
    url: "https://www.lanrenexcel.com/excel-textjoin-function/"
  - title: "Excel 中的键盘快捷方式 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/accessibility/excel/keyboard-shortcuts-in-excel"
---

# TEXTSPLIT 与 TEXTJOIN：混合分隔符拆分、去重和合并

TEXTSPLIT 可分别指定列和行分隔符。A2 示例 `甲， 乙;甲,,丙` 中的标点均用于分隔。若引号内可能含逗号，改用 CSV 导入工具。

1. B2 用 `=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(A2,"，",","),";",","),"；",",")` 统一分隔符。

2. D2 输入 `=TRIM(TEXTSPLIT(B2,,",",TRUE))`。第二个参数留空，逗号作为行分隔符，TRUE 跳过连续分隔符。 按 **Shift+F3** 可在 Mac 的 **公式生成器** 或 Windows 的 **插入函数** 中查看参数位置。
3. E2 用 `=UNIQUE(D2#)` 按出现顺序提取清洗后的不重复标签。

![四项合并成三个标签](./assets/split-clean-rejoin-tags.svg)

4. C2 输入 `=TEXTJOIN("、",TRUE,E2#)`，跳过清理后为空的项目。

5. 批量处理时将 C2 换成 `=IF(B2="","",TEXTJOIN("、",TRUE,UNIQUE(TRIM(TEXTSPLIT(B2,,",",TRUE)))))`。只向下填充 B:C，无需辅助溢出列。
