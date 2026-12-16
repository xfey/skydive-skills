---
name: wps-office-sheets-slicers
title: "切片器与透视表连接"
description: "联动筛选兼容的透视表，调整切片器按钮布局。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 表格", "切片器", "透视表连接", "双字段"]
sources:
  - title: "WPS表格协作模式数据透视表功能使用指南"
    url: "https://help.wps.cn/c/et-sjtsb/2104459935802314753"
  - title: "Guide to Using PivotTable Feature in Sheets Collaboration Mode for Mac"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2122259106508816385-guide-to-using-pivottable-feature-in-sheets-collaboration-mode-for-mac"
  - title: "How to use Slicers to filter pivot tables in Excel"
    url: "https://www.wps.com/academy/how-to-use-slicers-to-filter-pivot-tables-in-excel-quick-tutorials-1862293/"
---

# 切片器与透视表连接

表格中点击透视表内部。协作模式选 `插入 > 数据透视表 > 切片器`，部分本地版本直接用 `插入 > 切片器`。

1. 选定字段，每个不同项生成一个按钮。单击某项筛选已连接的透视表，源数据行保留。

2. 要选多项可开启多选，再点各按钮。清除切片器筛选后，该字段恢复全选，其他字段仍可能有限制。

![切片器 · 透视表连接 · 双字段](./assets/sheets-slicers.svg)

3. 右键 **切片器设置**，在 **数据透视表连接** 中勾选要响应筛选的兼容透视表。

4. 按钮的列数、高度、宽度与外框大小分别设置。第二个字段的切片器与第一个条件取交集。
