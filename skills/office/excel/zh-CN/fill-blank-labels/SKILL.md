---
name: excel-fill-blank-labels
title: "用定位条件批量补齐空白分组并转成固定值"
description: "选中空值，一次填入引用上一行的相对公式，再用选择性粘贴固定分组名称。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [定位条件, 空值, 批量填充, 选择性粘贴, 数据清洗]
sources:
  - title: "在 Excel 中查找和选择满足特定条件的单元格 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/find-and-select-cells-that-meet-specific-conditions-in-excel"
  - title: "Excel 中的键盘快捷方式 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/accessibility/excel/keyboard-shortcuts-in-excel"
  - title: "How to fill in missing data part 2 (video) | Exceljet"
    url: "https://exceljet.net/videos/how-to-fill-in-missing-data-part-2"
  - title: "定位条件之如何在不相邻的空格快速填充函数或文本 | 知乎"
    url: "https://zhuanlan.zhihu.com/p/7986952634"
---

# 用定位条件批量补齐空白分组并转成固定值

导出的订单表只在每组首行写分店。A2 为 **东店**，A3:A4 为空，A5 为 **西店**，A6 为空。

1. 清除筛选，从上到下选中分店列 **A2:A6**。若原来是合并单元格，先选 `开始 > 合并后居中 ▾ > 取消合并单元格`。遇到小计行或分隔行时，分段处理。
2. Mac 和 Windows 都可按 **Ctrl+G**，选 `定位条件 > 空值 > 确定`。若单元格里有空格，或公式返回 `""`，就不会被选中。

![定位条件仅选中 A3、A4 和 A6，保留已有的两个分店名](./assets/blanks.svg)

3. 保持多选，输入 `=`，按一次 **↑**。若活动单元格是 A3，编辑栏显示 `=A2`。按 **Cmd+Return**（Windows **Ctrl+Enter**），A4 会引用 A3，A6 则引用 A5。
4. 重新选中连续区域 **A2:A6**，按 **Cmd+C**（Windows **Ctrl+C**）复制。按 **Cmd+Option+V**（Windows **Ctrl+Alt+V**），选 `数值 > 确定`。这一段中的所有公式都会变成当前结果。
5. 选中订单表全部列，执行 `数据 > 排序`。分店名已固定，会随订单一起移动，不再依赖上一行。

![选择性粘贴为数值后，逐行引用变成五个固定的分店名](./assets/values.svg)
