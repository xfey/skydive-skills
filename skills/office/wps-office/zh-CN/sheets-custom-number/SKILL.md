---
name: wps-office-sheets-custom-number
title: "自定义数字格式与显示精度"
description: "控制补零、可选小数位、单位与负数外观，保留原数值。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 表格", "自定义数字格式", "补零", "小数", "负数"]
sources:
  - title: "WPS表格数字格式功能使用指南"
    url: "https://help.wps.cn/c/et-sjgs/2104459975040028674"
  - title: "WPS Sheets Number Format Feature User Guide for Mac"
    url: "https://help.wps.com/c/wps-sheets-editing-collaboration/2117423003518550018-wps-sheets-number-format-feature-user-guide-for-mac"
  - title: "How to create custom number format with text in Excel"
    url: "https://www.wps.com/academy/how-to-create-custom-number-format-with-text-in-excel-quick-tutorials-1864688/"
---

# 自定义数字格式与显示精度

在表格中选中区域，右键 `设置单元格格式 > 数字 > 自定义`，输入格式代码，先看示例再应用。

1. `0` 强制显示数字，`#` 表示可选位。`00000` 让 37 显示为 00037，计算时仍是 37。

2. `0.0#` 固定一位小数，第二位按需显示。显示时的舍入不改变求和使用的原数值。

![补零 · 小数 · 负数](./assets/sheets-custom-number.svg)

3. 用 `0.0" kg"` 添加可见单位。要单设负数样式，`0.0;(0.0);"-";@` 的四段依次对应正数、负数、零和文本。

4. 长编号要保留每一位时，在录入前先设文本格式。自定义补零无法恢复数值转换时已经丢失的有效数字。
