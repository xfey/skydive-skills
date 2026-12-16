---
name: excel-copy-visible-summary
title: "定位可见单元格：复制折叠或筛选后的数值"
description: "排除隐藏行列，将可见结果紧凑粘贴为不带公式的数值。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [可见单元格, 定位条件, 粘贴数值, 分级显示]
sources:
  - title: "仅复制可见的单元格 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/copy-visible-cells-only"
  - title: "粘贴选项 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/paste-options"
  - title: "对数据透视表中的数据进行分组或取消分组 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/get-started/group-or-ungroup-data-in-a-pivottable"
  - title: "Excel 中的键盘快捷方式 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/accessibility/excel/keyboard-shortcuts-in-excel"
---

# 定位可见单元格：复制折叠或筛选后的数值

**可见单元格** 只选取矩形区域内显示的部分。粘贴到无筛选、无隐藏行列的目标区域，结果会连续排列。

1. 点击分级显示按钮，只显示需要的小计。右键不需要的列标，点 **隐藏**。

2. 框选完整矩形报表，含表头，排除不需要的总计行。Mac 按 Control+G，Windows 按 Ctrl+G，点 **定位条件**。
3. 选 **可见单元格 > 确定**。也可在 Mac 按 **Shift+Cmd+星号**，Windows 按 **Alt+分号** 直接选择。保持多区域选中。

![可见的第 1、5、9 行连续排入新表](./assets/copy-visible-summary.svg)

4. 按 Cmd+C（Windows 用 Ctrl+C）复制。只点目标左上角单元格，选 `开始 > 粘贴 ▾ > 值` 固定小计结果。

5. 结果行列紧凑排列。按需在目标区域设置数字格式。复制后在源表取消隐藏不需要的列。
