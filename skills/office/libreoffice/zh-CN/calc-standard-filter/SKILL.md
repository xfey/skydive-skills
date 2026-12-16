---
name: libreoffice-calc-standard-filter
title: "标准筛选与模式匹配"
description: "组合比较条件、精确文字模式及结果复制位置。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "标准筛选", "正则表达式", "条件"]
sources:
  - title: "应用筛选"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/filters.html"
  - title: "选项"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/12040201.html"
---

# 标准筛选与模式匹配

在数据区域内单击，打开`数据 > 更多筛选 > 标准筛选`。

1. 依次设置字段、比较方式和值。同一字段使用两个条件可以限定区间。

2. 用**与**连接 `>=10` 和 `<20` 得到左闭右开区间。用**或**则任一条件成立即可。

![字段 · 并且 · 结果](./assets/calc-standard-filter.svg)

3. 在选项中启用正则表达式，用等于和 `^[A-Z]{2}[0-9]+$` 匹配整个文本。只接受大写时还要区分大小写。

4. 指定复制目标可另存符合条件的记录。未指定时在原处隐藏不匹配的行。
