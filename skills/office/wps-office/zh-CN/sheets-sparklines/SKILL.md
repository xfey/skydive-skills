---
name: wps-office-sheets-sparklines
title: "迷你图数据区域与盈亏显示"
description: "在单元格内展示一组趋势，向下批量生成逐行迷你图。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 表格", "迷你图", "数据范围", "柱形", "盈亏"]
sources:
  - title: "WPS表格迷你图功能使用指南"
    url: "https://help.wps.cn/c/et-bjyxz/2118183496525066241"
  - title: "WPS Sheets Sparklines Feature User Guide"
    url: "https://help.wps.com/c/wps-slides-editing-collaboration/2118183496525066241-wps-sheets-sparklines-feature-user-guide"
---

# 迷你图数据区域与盈亏显示

在表格中选中 H2，点 `插入 > 迷你图 > 折线`。旧版 XLS 格式不支持时先另存为 XLSX。

1. 在 **创建迷你图** 中把数据范围设为 B2:E2，位置范围设为 H2。源数据顺序决定绘图顺序。

2. 折线突出走势，柱形比较大小，盈亏只突出正负，不同大小的正值显示为相同高度。

![数据范围 · 柱形 · 盈亏](./assets/sheets-sparklines.svg)

3. 向下拖 H2 右下角填充柄，H3 会引用 B3:E3。数据点密集时加宽输出列。

4. 选中图形后在 **迷你图工具** 中切换类型或清除迷你图。源数值仍在原区域。
