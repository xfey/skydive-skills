---
name: wps-office-sheets-conditional-format
title: "条件格式公式与规则范围"
description: "用混合引用给整行着色，调整重叠规则的范围与顺序。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 表格", "条件格式", "基准格", "下一行", "结果"]
sources:
  - title: "WPS表格条件格式功能使用指南"
    url: "https://help.wps.cn/c/et-bjyxz/2104459958829043714"
  - title: "How to highlight every other row in Excel?"
    url: "https://www.wps.com/academy/how-to-highlight-every-other-row-in-excel-quick-tutorials-1862340/"
---

# 条件格式公式与规则范围

表格中选 A2:F100，让 A2 为活动单元格，点 `开始 > 条件格式 > 新建规则`，选使用公式确定格式的类型。

1. 输入 `=AND(ISNUMBER($D2),$D2<0)` 并指定填充色。公式以选区左上角为基准。

2. 美元符固定 D 列，同一行六格都看 D 列。行号相对变化，下一行检查 D3。双重锁定会让所有行只看 D2。

![基准格 · 下一行 · 结果](./assets/sheets-conditional-format.svg)

3. 打开 **管理规则** 核对应用范围，把更具体的规则移到与它冲突的填充规则上方。

4. 比较大小用数据条，区分阈值用图标集。清除规则只去动态效果，保留数值。
