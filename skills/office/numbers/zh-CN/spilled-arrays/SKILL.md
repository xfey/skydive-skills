---
name: numbers-spilled-arrays
title: "溢出数组、FILTER 与 UNIQUE"
description: "用一个公式返回大小可变的区域，并用 # 引用完整结果。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["溢出数组", "FILTER", "UNIQUE", "XLOOKUP"]
sources:
  - title: "Mac 版 Numbers 表格的新功能 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan700f60676/mac"
  - title: "FILTER 函数 · 公式与函数帮助 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/functions/ffa43c4aa6ee/web"
  - title: "UNIQUE 函数 · 公式与函数帮助 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/functions/ffac78ffce8b/web"
  - title: "XLOOKUP 函数 · 公式与函数帮助 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/functions/ffa6df8dc1ac/web"
---

# 溢出数组、FILTER 与 UNIQUE

用一个公式返回大小可变的区域，并用 # 引用完整结果。

1. 在 Numbers 表格 14.4 或更高版本中选中空白正文单元格，如 E2，键入 `=UNIQUE(A2:A20)`。不同值从该格溢出到相邻单元格。

2. 在起始单元格编辑公式。在同一张表格的下方和右侧留出空间。若放不下结果，移走阻挡的值或添加正文行列。

3. 在另一列输入 `=SORT(E2#)`。溢出范围运算符会随整个结果的大小变化而调整。第二个公式应放在该输出范围之外。

![输入 → A · B · A → 3 行 · E2 → UNIQUE → A · E2# → E2:E3 → A · B](./assets/diagram.svg)

4. 用 `=FILTER(A2:C20,C2:C20>0,"—")` 返回符合条件的行的全部三列。条件为每个输入行提供一个判断值。没有匹配行时返回破折号。

5. 在空白区域用 `=XLOOKUP(F2,A2:A20,B2:D20)` 进行多列查找。一个匹配键可返回三个相邻值，需留出三格。
