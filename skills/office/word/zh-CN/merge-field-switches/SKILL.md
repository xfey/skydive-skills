---
name: word-merge-field-switches
title: "MERGEFIELD 数字与日期格式开关"
description: "用 Word 域开关控制 Excel 数值和日期的合并显示，定位格式失效的原因。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["合并域", "数字图片开关", "日期格式", "邮件合并"]
sources:
  - title: "设置域结果格式 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/format-field-results"
  - title: "字段代码：MergeField 字段 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/field-codes-mergefield-field"
  - title: "在 Word 中使用 Excel 电子表格进行邮件合并 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/mail-merge-using-an-excel-spreadsheet"
---

# MERGEFIELD 数字与日期格式开关

邮件合并可能不保留 Excel 的显示格式。**MERGEFIELD** 的格式开关作用于 Word 实际收到的值。

1. 从`邮件 > 插入合并域`添加域。选中按 `Shift+F9`，或用 `⌥F9`（`Alt+F9`）切换全部域代码。Mac 必要时加 Fn。在已有括号内编辑。

2. 金额列 Amount 若为数值，使用 `{ MERGEFIELD Amount \# "#,##0.00" }`。0 表示必须显示一位，# 表示可选数字。小数点和分组符要符合区域设置。

![输入值、域开关与合并结果](./assets/merge-field-switches.svg)

3. 真正的日期列用 `{ MERGEFIELD Date \@ "yyyy-MM-dd" }`。大写 M 代表月，小写 m 代表分钟。两平台的开关写法相同，都要保留反斜杠。

4. 切回结果按 `F9`，再点**预览结果**。`\* MERGEFORMAT` 保留域结果的文字格式，不能代替数字格式。若源列混有文字和数字，可统一类型或另建文本辅助列合并。
