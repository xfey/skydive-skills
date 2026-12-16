---
name: excel-stack-branch-tables
title: "VSTACK 与 HSTACK：列重排、数组拼接与来源标记"
description: "用 CHOOSECOLS 统一列序，逐行生成来源标签，避免数组高度不一致产生填充值。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [VSTACK, HSTACK, CHOOSECOLS, 动态数组]
sources:
  - title: "VSTACK 函数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/functions/vstack-function"
  - title: "HSTACK 函数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/functions/hstack-function"
  - title: "Excel VSTACK function | Exceljet"
    url: "https://exceljet.net/functions/vstack-function"
  - title: "Excel 中的键盘快捷方式 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/accessibility/excel/keyboard-shortcuts-in-excel"
  - title: "动态数组公式和溢出的数组行为 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/dynamic-array-formulas-and-spilled-array-behavior"
---

# VSTACK 与 HSTACK：列重排、数组拼接与来源标记

**VSTACK** 按列位置纵向拼接，**HSTACK** 横向并列。示例中源甲表的列顺序是编号、数值，源乙表为数值、编号。编号为空表示该行不参与拼接。

1. 选中各源区域，按 **Cmd+T**（Windows **Ctrl+T**）转为表格，在 **表设计**（Mac 部分版本为 **表格**）中设置表名。另建汇总表，在 A1:C1 写来源、编号、数值。

2. 在 A2 试算 `=CHOOSECOLS(源乙,2,1)`，确认第一列为编号。VSTACK 按位置对齐。
3. A2 改为 `=HSTACK(IF(源甲[编号]<>"","源甲",""),源甲)`。IF 生成与源表等高的来源标签列。

![HSTACK 添加标签，CHOOSECOLS 调整列序](./assets/stack.svg)

4. 最终在 A2 输入 `=LET(e,HSTACK(IF(源甲[编号]<>"","源甲",""),源甲),w,HSTACK(IF(源乙[编号]<>"","源乙",""),CHOOSECOLS(源乙,2,1)),s,VSTACK(e,w),FILTER(s,CHOOSECOLS(s,1)<>"",""))`。

5. 用 `A2#` 引用结果。HSTACK 给较短的列补 `#N/A`，VSTACK 给列数不足的行补 `#N/A`。溢出区域只能在左上角修改公式。

![VSTACK 按位置对齐列](./assets/stack-branch-tables.svg)
