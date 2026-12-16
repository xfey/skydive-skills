---
name: wps-office-sheets-goal-seek
title: "单变量求解与可变单元格"
description: "给定公式结果，反推一个输入值。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS 表格", "单变量求解", "目标单元格", "目标值", "可变单元格"]
sources:
  - title: "WPS表格单变量求解功能使用指南"
    url: "https://help.wps.cn/c/et-dyyfx/2104459972909322242"
  - title: "WPS Sheets Goal Seek Guide for Mac"
    url: "https://help.wps.com/c/wps-sheets-import-analysis/2120362310659555329-wps-sheets-goal-seek-guide-for-mac"
---

# 单变量求解与可变单元格

Mac 或 Windows 表格打开 `数据 > 模拟分析 > 单变量求解`。结果公式必须直接或间接引用一个数值输入。

1. **目标单元格** 选含公式的 B2，例如 `=A2*1.2`。**目标值** 输入 120。

2. **可变单元格** 选可被求解器改写的输入格 A2。本例反推的数值为 100。

![目标单元格 · 目标值 · 可变单元格](./assets/sheets-goal-seek.svg)

3. 点确定后，在状态框比较实际结果与目标值。确认保留新输入，取消则恢复原值。

4. 非线性公式可能随初值不同得到不同的根。多个变量或需要限制范围时用规划求解。
