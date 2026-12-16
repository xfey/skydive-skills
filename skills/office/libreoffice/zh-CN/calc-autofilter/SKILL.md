---
name: libreoffice-calc-autofilter
title: "自动筛选与可见行"
description: "组合多列筛选条件，计算可见记录的汇总值。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "自动筛选", "可见行", "SUBTOTAL"]
sources:
  - title: "添加自动筛选"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/autofilter.html"
  - title: "自动筛选"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/12040100.html"
---

# 自动筛选与可见行

选中标题和数据，选择`数据 > 自动筛选`或按 `⌘⇧L`（`Ctrl+Shift+L`）。

1. 打开列标题箭头，搜索并勾选要保留的项。同一列勾选多项表示满足任一项。

2. 在另一列继续筛选。只有同时符合两列条件的记录才会显示。

![同一列 · 另一列 · 可见行求和](./assets/calc-autofilter.svg)

3. 在数据外用 `=SUBTOTAL(9;B2:B100)` 汇总筛选结果。代码 `109` 还会排除手动隐藏的行。

4. 勾选全部值可清除单列条件，也可用`数据 > 更多筛选 > 重置筛选`恢复所有行。
