---
name: excel-regex-order-codes
title: "正则文本处理：提取、替换与整串验证"
description: "设置匹配边界、大小写和返回模式，清理分隔符后验证完整字符串。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [REGEXEXTRACT, REGEXREPLACE, REGEXTEST, 正则表达式]
sources:
  - title: "REGEXEXTRACT 函数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/functions/regexextract-function"
  - title: "REGEXREPLACE 函数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/functions/regexreplace-function"
  - title: "REGEXTEST 函数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/functions/regextest-function"
  - title: "Excel REGEXEXTRACT function | Exceljet"
    url: "https://exceljet.net/functions/regexextract-function"
---

# 正则文本处理：提取、替换与整串验证

Microsoft 365 的正则函数采用 PCRE2 语法。示例从 A2 提取两个英文字母和四位数字，允许中间有一个空格或连字符。

1. F1 以文本存放 `(?<![A-Z0-9])[A-Z]{2}[- ]?[0-9]{4}(?![A-Z0-9])`。前后断言排除紧邻的英文字母或数字。

2. B2 输入 `=IFNA(REGEXEXTRACT(A2,$F$1,0,1),"")`。返回模式 0 取首次匹配，1 取全部匹配，2 返回首次匹配的捕获组。最后一个参数 1 表示忽略大小写。
3. C2 输入 `=UPPER(REGEXREPLACE(B2,"[- ]",""))`，只清理已提取编码内的分隔符。

![边界断言排除五位数字](./assets/regex-order-codes.svg)

4. D2 输入 `=REGEXTEST(C2,"^[A-Z]{2}[0-9]{4}$")` 验证整串。将 B:D 向下填充。

5. 选 `数据 > 筛选`，D 列勾选 **FALSE**，集中处理未匹配的文本。结果保留为文本，四位数字完整显示。
