---
name: wps-office-sheets-lookup
title: "VLOOKUP 与 XLOOKUP 精确匹配"
description: "指定查找列和返回区域，处理缺失值与重复键。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 表格", "VLOOKUP", "XLOOKUP", "反向查找"]
sources:
  - title: "VLOOKUP函数 查询指定条件的结果-WPS学堂"
    url: "https://www.wps.cn/learning/course/detail/id/46.html"
  - title: "XLOOKUP函数的 使用方法-WPS学堂"
    url: "https://www.wps.cn/learning/course/detail/id/330330.html"
  - title: "How to use the VLOOKUP function"
    url: "https://www.wps.com/academy/how-to-use-the-vlookup-function/1864293/"
  - title: "The Advanced XLOOKUP Function"
    url: "https://www.wps.com/academy/the-advanced-xlookup-function/1863321/"
---

# VLOOKUP 与 XLOOKUP 精确匹配

点表格编辑栏旁的 **插入函数**，选 **查找与引用** 或搜索 `VLOOKUP`。

1. `=VLOOKUP(E2,$A$2:$C$100,3,FALSE)` 用区域首列 A 查找，从 A 起数第 3 列返回 C。FALSE 指定精确匹配。

2. 下拉填充前固定表区域。省略第四参数会采用近似匹配，键列需升序排列才可靠。

![VLOOKUP · XLOOKUP · 反向查找](./assets/sheets-lookup.svg)

3. 函数列表支持 XLOOKUP 时，用 `=XLOOKUP(E2,$C$2:$C$100,$A$2:$A$100,"—")` 查 C 列、向左返回 A 列。两个区域高度需相等。

4. XLOOKUP 第四参数指定未找到时的结果。重复键默认返回首项。在备用值后加 `,0,-1` 可反向精确查找。
