---
name: excel-validate-unique-codes
title: "自定义数据验证：限定位数、字符类型与唯一性"
description: "组合文本、长度和重复检查，设置停止警告，并复核可能绕过验证的粘贴数据。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [数据验证, COUNTIF, 唯一编号, 停止]
sources:
  - title: "将数据有效性应用于单元格 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/get-started/apply-data-validation-to-cells"
  - title: "Data validation unique values only - Excel formula | Exceljet"
    url: "https://exceljet.net/formulas/data-validation-unique-values-only"
---

# 自定义数据验证：限定位数、字符类型与唯一性

自定义验证公式在允许输入时须返回 TRUE。以 A2:A500 为例，只接受不重复的六位数字文本，并保留前导零。

1. 从 A2 开始选 A2:A500。录入前在 `开始 > 数字格式` 中选 **文本**。

2. 选 `数据 > 数据验证 > 设置`，**允许** 选 **自定义**。保留 **忽略空值** 以便预留空行。
3. 公式填 `=IFERROR(AND(ISTEXT(A2),LEN(A2)=6,TEXT(--A2,"000000")=A2,COUNTIF($A$2:$A$500,A2)=1),FALSE)`。只让当前行引用变化。

![位数、数字格式和唯一性同时通过](./assets/validate-unique-codes.svg)

4. 在 **出错警告** 中启用警告，样式选 **停止**。提示填“请输入未使用的六位编号”。连续两行试填 `001279`。

5. 粘贴可能绕过验证。将同一公式放在 B2，仍引用 A2，向下填充，在已录入行中筛出 FALSE 复核导入数据。
