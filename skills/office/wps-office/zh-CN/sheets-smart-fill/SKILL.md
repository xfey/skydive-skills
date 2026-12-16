---
name: wps-office-sheets-smart-fill
title: "智能填充与等差等比序列"
description: "用样例提取文本，或用步长和终止值控制数列。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 表格", "智能填充", "等差序列", "等比序列"]
sources:
  - title: "WPS表格智能填充功能使用指南"
    url: "https://help.wps.cn/c/et-bjyxz/2104459958577385474"
  - title: "WPS表格序列功能使用指南"
    url: "https://help.wps.cn/c/et-bjyxz/2104459953351282689"
  - title: "Guide to Using Smart Fill in WPS Sheets on Mac"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2117805205226041345-guide-to-using-smart-fill-in-wps-sheets-on-mac"
---

# 智能填充与等差等比序列

在表格源列旁输入一到两个结果示例，选中示例后用 `开始 > 填充 > 智能填充`，快捷键为 `Control+E`（Windows `Ctrl+E`）。

1. 选长度不同的样例，让 WPS 区分按分隔符提取和按固定位置提取。

2. 智能填充写入结果值。以后改源列，结果不会联动，需要跟随变化时用公式。

![智能填充 · 等差序列 · 等比序列](./assets/sheets-smart-fill.svg)

3. 明确数列规律时选中初值，打开 `开始 > 填充 > 序列`。向右填选行，向下填选列。

4. 初值 2、步长 3 时，等差序列每次加 3，等比序列每次乘 3。终止值限定填充范围。
