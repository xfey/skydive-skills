---
name: wps-office-sheets-recalculation
title: "计算模式与局部重算"
description: "区分单表与全部重算，控制模拟运算表的计算时机。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 表格", "手动计算", "当前工作表", "全部公式"]
sources:
  - title: "WPS表格计算选项功能使用指南"
    url: "https://help.wps.cn/c/et-gsyhs/2104459972036907009"
  - title: "WPS Sheets Calculation Options Feature Guide for Mac"
    url: "https://help.wps.com/c/wps-sheets-formulas-functions/2119731668187656193-wps-sheets-calculation-options-feature-guide-for-mac"
---

# 计算模式与局部重算

表格中展开 `公式 > 计算选项`。**自动计算** 在输入变化时更新相关结果。

1. 批量修改相互引用的数据时可用 **手动计算**。下一次计算之前，屏幕上可能仍是旧值。

2. 当前工作表重算用 `Shift+Fn+F9`（Windows `Shift+F9`）。有跨表依赖时用 `Fn+F9`（Windows `F9`）全部重算。

![手动计算 · 当前工作表 · 全部公式](./assets/sheets-recalculation.svg)

3. 选 **除模拟计算表外，自动重算** 可暂缓模拟运算表，普通公式继续更新。

4. 重算使用簿内现有数值。外部导入数据需先刷新连接，再重算相关公式。
