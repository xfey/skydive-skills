---
name: numbers-let-lambda
title: "LET 变量与 MAP 中的 LAMBDA 计算"
description: "在 Numbers 表格 14.4 或更高版本中命名中间值，测试局部函数并将其应用到范围内。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["LET", "LAMBDA", "LAMBDA.APPLY", "MAP"]
sources:
  - title: "Mac 版 Numbers 表格的新功能 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan700f60676/mac"
  - title: "LET 函数 · 公式与函数帮助 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/functions/ffa911b361ce/web"
  - title: "LAMBDA 函数 · 公式与函数帮助 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/functions/ffa81643bf11/web"
  - title: "MAP 函数 · 公式与函数帮助 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/functions/ffa7bf25643c/web"
---

# LET 变量与 MAP 中的 LAMBDA 计算

在 Numbers 表格 14.4 或更高版本中命名中间值，测试局部函数并将其应用到范围内。

1. 键入 `=` 并在函数浏览器中选取 **LET**。成对输入名称和值，最后输入表达式。`=LET(base,3,base^2+base)` 中两处 base 都代表 3。

2. 名称显示为符号，可在表达式后面继续引用。LET 接受 1 至 126 对名称和值。用 `=LET(total,SUM(A2:A4),IF(total=0,0,A2/total))` 可复用求和结果。

3. 用 `LAMBDA(x,x^2)` 定义子公式，末个参数是计算式。在单元格中单独使用 LAMBDA 会报错。用 `=LAMBDA.APPLY(3,LAMBDA(x,x^2))` 测试可得到 9。

![输入 → A2:A4 → 2 · 3 · 4 · 子公式 → x → x² → 3 → 9 · 逐项映射 → B2# → 4 · 9 · 16](./assets/diagram.svg)

4. 在 B2 输入 `=MAP(A2:A4,LAMBDA(x,x^2))`。每个输入依次传给 x。结果溢出到 B2:B4，可用 `B2#` 整体引用。

5. Numbers 表格中的 LAMBDA 仅在定义它的单元格中有效，不能嵌套定义。导入 Excel 时，引用命名 LAMBDA 的各个公式会得到本地副本。
