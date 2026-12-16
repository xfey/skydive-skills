---
name: numbers-pop-up-menus
title: "从已有值创建弹出式菜单"
description: "把已有数据变成去重列表，设定默认项并用键盘选择。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["弹出式菜单", "从空白页开始", "从第一项开始"]
sources:
  - title: "在 Mac 上的 Numbers 表格中为单元格添加控制 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/add-checkboxes-and-other-controls-to-cells-tan2a2aa073d/mac"
  - title: "在 Mac 上的 Numbers 表格中格式化日期、货币等 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan23393f3a/mac"
---

# 从已有值创建弹出式菜单

把已有数据变成去重列表，设定默认项并用键盘选择。

1. 选择最多 250 个有数据的单元格，在`格式 > 单元格 > 数据格式`中选取**弹出式菜单**。重复值只生成一个选项，各格保留原值。

2. 空白选区会生成占位项目。连按可改名，用 **+** 或 **−** 增删项目，拖移可重新排序。上限为 250 项。

3. 选取**从空白页开始**可把尚未选择的单元格留空。**从第一项开始**则默认显示列表首项。

![来源 → A · B · A → 3 个单元格 · 菜单 → A · B → 2 个项目 · 默认值 → ∅ 或 A → 空白或首项](./assets/diagram.svg)

4. Numbers 表格可识别数字、日期和持续时间。星级评分转换为数字，复选框则转换为文本“true”或“false”。

5. 选择单元格，按空格键，用方向键移动，再按空格键确认。改为**文本**格式可移除菜单并保留所选标签。
