---
name: wps-office-sheets-pivot-layout
title: "数据透视表字段布局与刷新"
description: "摆放行列维度，切换汇总方式，处理源表新增记录。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 表格", "数据透视表", "行", "列", "值"]
sources:
  - title: "WPS表格协作模式数据透视表功能使用指南"
    url: "https://help.wps.cn/c/et-sjtsb/2104459935802314753"
  - title: "Guide to Using PivotTable Feature in Sheets Collaboration Mode for Mac"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2122259106508816385-guide-to-using-pivottable-feature-in-sheets-collaboration-mode-for-mac"
  - title: "Learn pivot table from the beginning"
    url: "https://www.wps.com/academy/learn-pivot-table-from-the-beginning/1861480/"
  - title: "How to Refresh the Pivot Table in WPS Spreadsheet"
    url: "https://www.wps.com/academy/how-to-refresh-the-pivot-table-in-wps-spreadsheet-quick-tutorials-1861749/"
---

# 数据透视表字段布局与刷新

表格中选连续数据区的单元格，确保列标题唯一，点 `插入 > 数据透视表`。确认范围，选新工作表或空白目标位置。

1. 点击透视表显示字段窗格。协作模式下选 **字段配置**，把类别拖到行、期间拖到列、金额拖到值。

2. 筛选器作用于整张透视表。交换两个行字段的位置会改变外层分组和内层分组。

![行 · 列 · 值](./assets/sheets-pivot-layout.svg)

3. 打开值字段设置选求和、计数或平均值。默认变成计数时检查源列是否含文本金额，转为数字后刷新。

4. 修改源数据后右键透视表刷新。新增行超出范围时先扩展 **数据来源**。协作模式可从 **显示配置** 设置总计。
