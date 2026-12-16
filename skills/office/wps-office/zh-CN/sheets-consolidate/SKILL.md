---
name: wps-office-sheets-consolidate
title: "按位置或标签合并计算"
description: "按位置或行列标题汇总多个来源区域。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 表格", "按位置", "按标签", "函数"]
sources:
  - title: "WPS表格合并计算功能使用指南"
    url: "https://help.wps.cn/c/et-bjyxz/2104459948955652097"
  - title: "WPS表格合并表格功能使用指南"
    url: "https://help.wps.cn/c/et-bjyxz/2104459948678828034"
---

# 按位置或标签合并计算

表格中在空白输出区点左上角，选 `数据 > 合并计算`。逐行追加原始记录另用 **合并表格**。

1. 选择求和、计数、平均值等函数。在 **引用位置** 框选择源区域，每个来源都要点一次 **添加**。

2. 同构区域可不勾标签选项，按位置汇总。各源区第一个数据格都进入结果中的同一位置。

![按位置 · 按标签 · 函数](./assets/sheets-consolidate.svg)

3. 行序不同就连同行标签取数并勾选最左列，列标签对应首行。标签拼写有差异会分别汇总。

4. WPS 合并计算生成静态结果，源数据修改后需重新执行。清空目标区的结果不会删除来源表记录。
