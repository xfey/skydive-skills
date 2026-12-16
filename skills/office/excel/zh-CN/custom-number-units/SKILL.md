---
name: excel-custom-number-units
title: "自定义数字格式：百万缩放、万亿单位与条件颜色"
description: "区分逗号显示缩放和万、亿数值换算，设置正负零分段及条件颜色代码。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [自定义数字格式, 百万, 万, 亿, 颜色代码]
sources:
  - title: "查看有关自定义数字格式的准则 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/review-guidelines-for-customizing-a-number-format"
  - title: "Excel custom number formats | Exceljet"
    url: "https://exceljet.net/articles/custom-number-formats"
  - title: "Excel 数字格式 6 个应用实例 - 懒人Excel"
    url: "https://www.lanrenexcel.com/6-excel-number-format-examples/"
---

# 自定义数字格式：百万缩放、万亿单位与条件颜色

自定义格式只改变显示，辅助公式会换算实际数值。以下以 A2 为源值，英文句点作小数点，逗号作千位分隔符。

1. 按 Cmd+1（Windows 用 Ctrl+1）。选 `数字 > 自定义`，在 **类型** 输入 `#,##0.0,,"M"`。末尾两个逗号将显示值缩小一百万倍。

2. 若负数用红色括号、零显示短横线，用 `#,##0.0,,"M";[红色](#,##0.0,,"M");"-"`。三段依次对应正数、负数、零。
3. B2 输入 `=A2/10000`，格式设为 `#,##0.0"万"`。C2 输入 `=A2/100000000`，格式设为 `0.00"亿"`。

![同一笔金额的三种单位](./assets/custom-number-units.svg)

4. 若要按原金额分档着色，另取一列引用原值，套用 `[红色][<0]-#,##0;[蓝色][>=1000000]#,##0;#,##0`。颜色放在条件前。

5. 合计时引用原金额列，避免单位混用。查看编辑栏可区分显示缩放和实际除法。
