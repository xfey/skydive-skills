---
name: excel-weighted-unit-cost
title: "SUMPRODUCT 与 SUMIF：按条件计算加权平均值"
description: "为加权和与权重合计指定相同条件，处理权重合计为零的情形。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [SUMPRODUCT, 加权平均, 加权和, 条件汇总]
sources:
  - title: "SUMPRODUCT 函数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/functions/sumproduct-function"
  - title: "Weighted average - Excel formula | Exceljet"
    url: "https://exceljet.net/formulas/weighted-average"
  - title: "Excel SUMPRODUCT 函数 - 懒人Excel"
    url: "https://www.lanrenexcel.com/excel-sumproduct-function/"
  - title: "Excel 中的键盘快捷方式 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/accessibility/excel/keyboard-shortcuts-in-excel"
---

# SUMPRODUCT 与 SUMIF：按条件计算加权平均值

条件加权平均值等于符合条件的权重与数值乘积之和除以同组权重之和。A:C 分别为组别、权重、数值。两个数值区域应覆盖相同记录。

1. E2:E10 填各组条件。源区域用绝对引用固定，条件 E2 保持相对引用，以便向下填充。 在编辑栏中用 **Cmd+T**（Windows **F4**）可切换引用方式。

2. F2 输入 `=SUMIF($A$2:$A$500,E2,$B$2:$B$500)` 计算分母，即本组权重合计。
3. G2 输入 `=SUMPRODUCT(--($A$2:$A$500=E2),$B$2:$B$500,$C$2:$C$500)`。双负号将匹配行转成 1，其余转成 0。

![加权和除以权重合计](./assets/weighted-unit-cost.svg)

4. H2 输入 `=IF(F2=0,"",G2/F2)`，将 F:H 向下填充。SUMPRODUCT 的三个数组必须等高。

5. 按 Cmd+1（Windows 用 Ctrl+1），选 **数值** 并保留两位小数。数值 8、12 对应权重 10、90 时，加权平均为 11.60，算术平均为 10。
