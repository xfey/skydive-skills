---
name: libreoffice-calc-xlookup
title: "XLOOKUP 匹配与搜索方式"
description: "选择对应数组，处理未匹配的键，支持从末行开始搜索。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "XLOOKUP", "匹配方式", "搜索方式"]
sources:
  - title: "XLOOKUP Function"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/func_xlookup.html"
  - title: "函数向导"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/04060000.html"
---

# XLOOKUP 匹配与搜索方式

用`插入 > 函数`查找 `XLOOKUP`。查找列和返回列的左右顺序不限。

1. `=XLOOKUP(E2;A2:A99;C2:C99;"")` 在 A 列查找 E2，返回 C 列同行值。两个数组要对应相同记录。

2. 第四个参数指定查找失败时的返回值。省略则显示 `#N/A`。

![查找值 · 查找数组 · 返回数组](./assets/calc-xlookup.svg)

3. 匹配方式 `0` 为精确匹配。`-1` 在无精确值时取较小的相邻值，`1` 则取较大值。

4. 在备用值后加 `;0;-1` 返回最后一个精确匹配项。二分搜索 `2` 与 `-2` 分别要求升序和降序数据。
