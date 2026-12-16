---
name: numbers-conditional-highlighting
title: "条件高亮标记与规则优先级"
description: "用动态阈值比较单元格，为重叠条件排序并复用规则组。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["条件高亮标记", "单元格引用", "合并规则"]
sources:
  - title: "在 Mac 上的 Numbers 表格中使用单元格条件 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan93f5de5c3/mac"
  - title: "在 Mac 上的 Numbers 表格中格式化日期、货币等 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan23393f3a/mac"
---

# 条件高亮标记与规则优先级

用动态阈值比较单元格，为重叠条件排序并复用规则组。

1. 选择单元格，打开`格式 > 单元格 > 条件高亮标记 > 添加规则`。选取**数字**、**文本**、**日期**、**持续时间**或**单元格**。最后一类可检查空白单元格。

2. 要使用可变阈值，点按**单元格引用**并选择对照单元格。对文本可匹配其中的字词。选择**日期晚于**时可输入日期或引用截止日期单元格。

3. 选择预设或**自定义样式**，设定文本和填充后点按**完成**。拖移规则名称可更改优先级，仅第一条匹配规则决定外观。

![数值 → B2 = 95 → C2 = 90 · 规则 1 → B2 > C2 → 首先匹配 · 规则 2 → B2 > 70 → 跳过](./assets/diagram.svg)

4. 把范围较窄的条件移到前面。若先判断是否大于 70，数值 95 就不会采用后面大于 90 的样式。

5. 同时选择来源和目标，用**显示高亮标记规则 > 合并规则**。从**高级选项**选取**选择匹配规则的单元格**，可一并移除其中某条规则。
