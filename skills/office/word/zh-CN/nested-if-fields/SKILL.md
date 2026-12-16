---
name: word-nested-if-fields
title: "嵌套 IF 域与条件页码文字"
description: "比较动态域的结果，让连续编号文档的末页返回不同文字。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["IF 域", "PAGE", "NUMPAGES", "嵌套域"]
sources:
  - title: "域代码：IF 字段 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/field-codes-if-field"
  - title: "在 Word 中插入、编辑和查看字段 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/insert-edit-and-view-fields-in-word"
  - title: "Using Fields in Microsoft Word - a Tutorial in the Intermediate Users' Guide to Microsoft Word"
    url: "https://www.addbalance.com/usersguide/fields.htm"
---

# 嵌套 IF 域与条件页码文字

**IF 域**比较两个表达式，从两种结果中返回一种。嵌套域在更新时提供当前值。

1. 双击页脚。按 `⌘F9`（`Ctrl+F9`）创建外层域。输入 `IF` 和一个空格，再用同一快捷键逐一创建内层域。

2. 组合成 `{ IF { PAGE } = { NUMPAGES } "结束" "下页续" }`。比较符两侧各留空格，空结果写作 `""`。

![IF 比较 PAGE 与 NUMPAGES](./assets/nested-if-fields.svg)

3. 用 `⌥F9`（`Alt+F9`）切换所有域代码与结果。选整个外层域按 `F9`。页面视图下各页分别读取自己的 PAGE 结果。

4. 此判断要求页码从 1 开始且中途不断号。针对从 1 起算的单独一节，把 NUMPAGES 换成 SECTIONPAGES，并把域放在该节已断开链接的页脚。
