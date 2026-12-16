---
name: numbers-text-delimiters
title: "TEXTBEFORE 与 TEXTAFTER 分隔提取"
description: "按首个、末个或模式定义的边界拆分文本，无需辅助列。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["TEXTBEFORE", "TEXTAFTER", "REGEX", "IFERROR"]
sources:
  - title: "TEXTBEFORE 函数 · 公式与函数帮助 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/functions/ffad3ecbbdca/web"
  - title: "TEXTAFTER 函数 · 公式与函数帮助 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/functions/ffa1190ffee5/web"
  - title: "REGEX 函数 · 公式与函数帮助 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/functions/ffac65c37db4/web"
---

# TEXTBEFORE 与 TEXTAFTER 分隔提取

按首个、末个或模式定义的边界拆分文本，无需辅助列。

1. 选择结果单元格，输入 `=TEXTBEFORE(A2,"-")`。对 `AA-BB-CC` 默认取第一个分隔符之前的 `AA`，并去掉分隔符。

2. 用 `=TEXTAFTER(A2,"-")` 保留 `BB-CC`。搜索字符串可含多个字符，包括两侧的空格。

3. 第三个参数为正时从左计数，为负时从右计数。`=TEXTAFTER(A2,"-",-1)` 返回 `CC`。

![来源 → AA-BB-CC → 2 个分隔符 · 之前 → 1 → AA · 之后 → −1 → CC](./assets/diagram.svg)

4. 要取中间字段，用 `=TEXTBEFORE(TEXTAFTER(A2,"-"),"-")`。分隔符不固定时可用模式，如 `=TEXTBEFORE(A2,REGEX("[0-9]+"))`。

5. 找不到指定匹配项会返回错误。用 `=IFERROR(TEXTBEFORE(A2,"-"),A2)` 可在失败时保留原始输入。
