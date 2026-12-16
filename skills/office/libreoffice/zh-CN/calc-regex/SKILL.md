---
name: libreoffice-calc-regex
title: "REGEX 提取与替换"
description: "显式使用 ICU 模式，区分条件函数的搜索设置。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "REGEX", "正则表达式", "通配符"]
sources:
  - title: "REGEX Function"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/func_regex.html"
  - title: "计算"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/optionen/01060500.html"
  - title: "正则表达式列表"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/01/02100001.html"
---

# REGEX 提取与替换

用`插入 > 函数`选择 `REGEX`，或在 Calc 单元格中直接输入表达式。

1. `=REGEX(A2;"[0-9]+")` 提取第一段连续数字。未匹配时返回 `#N/A`。

2. `=REGEX(A2;"([0-9]+)-([0-9]+)";"$2/$1")` 交换捕获组。替换时未匹配则保留原文。

![提取 · 替换 · 标记 g](./assets/calc-regex.svg)

3. 第四个参数用 `"g"` 可替换全部匹配项。如 `=REGEX(A2;"\s+";" ";"g")` 将连续空白压缩成单个空格。

4. COUNTIF 等函数的条件匹配方式可在`LibreOffice > 偏好设置`（`工具 > 选项`）的`LibreOffice Calc > 计算`中选正则表达式或通配符。REGEX 独立使用正则模式。
