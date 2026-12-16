---
name: libreoffice-calc-named-ranges
title: "命名区域、表达式与作用域"
description: "定义可复用引用，控制复制公式后的解析方式。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "命名区域", "作用域", "绝对引用"]
sources:
  - title: "定义名称"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/04070100.html"
  - title: "命名单元格"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/value_with_name.html"
  - title: "地址和引用，绝对和相对"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/relativ_absolut_ref.html"
---

# 命名区域、表达式与作用域

选中源单元格，打开`工作表 > 命名区域与表达式 > 定义`。

1. 名称应不含空格且不与单元格地址混淆。全局名称供各表使用，局部名称仅限指定工作表。

2. 固定区域可用 `$Sheet1.$B$2:$B$100` 这样的绝对地址。相对表达式的结果取决于计算位置。

![名称 · 引用 · 用法](./assets/calc-named-ranges.svg)

3. 在公式中使用名称，如 `=SUM(Values_A)`。编辑单元格引用时按 `F4` 循环切换行列锁定方式。

4. 从同一子菜单打开**管理**检查或修改定义。改变引用地址后，使用该名称的公式会随之更新。
