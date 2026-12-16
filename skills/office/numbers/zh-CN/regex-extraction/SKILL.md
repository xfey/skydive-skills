---
name: numbers-regex-extraction
title: "REGEX 条件与捕获组"
description: "匹配 ICU 模式，从文本中提取指定匹配项或子组。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["REGEX", "REGEX.EXTRACT", "ICU", "捕获组"]
sources:
  - title: "REGEX 函数 · 公式与函数帮助 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/functions/ffac65c37db4/web"
  - title: "REGEX.EXTRACT 函数 · 公式与函数帮助 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/functions/ffae63e7fd1f/web"
---

# REGEX 条件与捕获组

匹配 ICU 模式，从文本中提取指定匹配项或子组。

1. 键入 `=` 并在函数浏览器中搜索 **REGEX**。将其用作其他函数的条件或搜索模式。单独使用会返回模式文本。

2. 用 `=COUNTIF(A2:A30,REGEX("^AB-[0-9]+$",FALSE))` 统计完整代码。锚点限定首尾，FALSE 表示忽略大小写，默认区分大小写。

3. 直接提取可用 `=REGEX.EXTRACT(A2,"[A-Z]+-([0-9]+)",-1,1)`。从 `AB-12 CD-34` 中会返回捕获的数字 `34`。

![输入 → AB-12 CD-34 → 2 个匹配项 · 出现次数 → −1 → CD-34 · 捕获组 → 1 → 34](./assets/diagram.svg)

4. 第三个参数选择匹配项。省略取首项，−1 取末项，0 以数组返回全部匹配项。为溢出结果留出相邻空格。

5. 第四个参数指定圆括号内的组。省略时返回整个匹配项。使用 ICU 模式语法，并用英文直引号包围表达式。
