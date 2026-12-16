---
name: libreoffice-calc-formula-rules
title: "基于公式的条件格式"
description: "锁定判断列，让整行随条件改变样式。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "公式为", "混合引用", "COUNTIF"]
sources:
  - title: "应用条件格式"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/cellstyle_conditional.html"
  - title: "Conditional Formatting - Formula is"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/05120200.html"
  - title: "地址和引用，绝对和相对"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/relativ_absolut_ref.html"
---

# 基于公式的条件格式

从 A2 开始选中 `A2:F100`，打开`格式 > 条件格式 > 条件`。

1. 选**公式为**，输入 `$C2>0` 并指定样式。结果为真时当前计算的单元格套用样式。

2. 美元符号固定 C 列。相对行号 2 随行移动，因此第 3 行所有单元格都检查 C3。

![区域 · 判断 · 下一行](./assets/calc-formula-rules.svg)

3. 用 `$C2>$H$1` 共用固定阈值。如果把判断格写成 `$C$2`，所有行都会依赖同一个值。

4. 排除空白并标记重复项可用 `AND($C2<>"";COUNTIF($C$2:$C$100;$C2)>1)`。计数范围使用绝对引用。
