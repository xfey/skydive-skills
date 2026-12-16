---
name: wps-office-sheets-print-layout
title: "打印区域、重复标题与分页缩放"
description: "重复输出表头，只压缩横向宽度并保留纵向分页。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 表格", "打印区域", "打印标题", "按列缩放"]
sources:
  - title: "WPS表格打印区域功能使用指南"
    url: "https://help.wps.cn/c/et-bgdy/2104459967301537794"
  - title: "WPS表格打印标题功能使用指南"
    url: "https://help.wps.cn/c/et-bgdy/2104459967544807426"
  - title: "WPS表格打印缩放功能使用指南"
    url: "https://help.wps.cn/c/et-bjyxz/2104459967800659969"
  - title: "WPS表格分页预览功能使用指南"
    url: "https://help.wps.cn/c/et-bgdy/2104459966034857985"
  - title: "WPS Sheets Printing Guide for Mac"
    url: "https://help.wps.com/c/wps-sheets-sheet-printing/2118278853133119489-wps-sheets-printing-guide-for-mac"
---

# 打印区域、重复标题与分页缩放

表格中选定输出区域，点 `页面 > 打印区域 > 设置打印区域`。新增数据落在范围外时先取消原打印区域再重设。

1. 打开 `页面 > 打印标题`，顶端标题行填 `$1:$2`，左端标题列填 `$A:$A`。冻结窗格只管屏幕显示。

2. **打印缩放** 中长表选 **将所有列打印在一页**。整表一页还会压缩高度。手动缩放比例范围为 10% 至 400%。

![打印区域 · 打印标题 · 按列缩放](./assets/sheets-print-layout.svg)

3. 选 `视图 > 分页预览`，出现双箭头后拖动蓝色分页线。自动适应页数可能覆盖手动分页。

4. 按 `⌘P`（Windows `Ctrl+P`）查看打印输出。Mac 也可用 `Control+Option+P` 打印预览，在第二页查看重复标题。
