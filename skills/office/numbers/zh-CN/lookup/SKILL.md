---
name: numbers-lookup
title: "XLOOKUP 与 INDEX、MATCH 双向查找"
description: "选择查找方向，处理缺失键值，并分别定位行和列。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["XLOOKUP", "INDEX", "MATCH", "精确匹配"]
sources:
  - title: "XLOOKUP 函数 · 公式与函数帮助 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/functions/ffa6df8dc1ac/web"
  - title: "INDEX 函数 · 公式与函数帮助 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/functions/ffa59b4edb/web"
  - title: "MATCH 函数 · 公式与函数帮助 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/functions/ffa59a83d3/web"
---

# XLOOKUP 与 INDEX、MATCH 双向查找

选择查找方向，处理缺失键值，并分别定位行和列。

1. 键入 `=`，在函数浏览器中连按 **XLOOKUP**。用 `=XLOOKUP(E2,A2:A20,B2:B20,"—")` 在 A 列查找并返回 B 列对应值。

2. 第四个参数指定未找到时的返回值。匹配类型默认 0，即精确匹配。−1 表示精确或下一个较小值，1 表示精确或下一个较大值。

3. 要返回最后一个重复项，将搜索类型设为 −1，如 `=XLOOKUP(E2,A2:A20,B2:B20,"—",0,-1)`。二进制模式 2 和 −2 分别要求升序和降序。

![搜索 → A2:A5 → K · M · P · T · MATCH → P → 3 · INDEX → B2:B5 → B4](./assets/diagram.svg)

4. 用 `=MATCH(E2,A2:A20,0)` 返回从 1 开始的范围内位置。将其传给 `=INDEX(B2:B20,MATCH(E2,A2:A20,0))` 取得对应值。

5. 双向查找用 `=INDEX(B2:D20,MATCH(F2,A2:A20,0),MATCH(G2,B1:D1,0))`。行列标签应位于返回矩形之外。
