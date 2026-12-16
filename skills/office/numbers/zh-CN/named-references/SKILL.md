---
name: numbers-named-references
title: "表头名称与跨工作表引用"
description: "用表格和工作表名称限定范围，区分重名标签。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["表头名称", "单元格引用", "跨工作表", "跨表格"]
sources:
  - title: "在 Mac 上的 Numbers 表格中使用表格单元格中的数据计算值 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/calculate-values-using-data-in-table-cells-tan727173a8/15.4/mac/1.0"
  - title: "在 Mac 上更改 Numbers 表格设置 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/change-settings-tan2f9dbf1d8/16.0/mac/1.0"
  - title: "在 Mac 上的 Numbers 表格中添加或移除行和列 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan504013a74/mac"
---

# 表头名称与跨工作表引用

用表格和工作表名称限定范围，区分重名标签。

1. 在目标单元格键入 `=`，点按另一个表格中的单元格。Numbers 表格会自动加入表名，如 `=表格 2::B2`。

2. 编辑时点按另一个工作表标签，再选择范围。`=SUM(工作表 2::表格 1::C2:C8)` 用双冒号分隔三个层级。

3. 在同一表格中，用 `=SUM(C)` 引用整列，用 `=SUM(2:2)` 引用整行。将结果放在被引用的正文单元格之外以避免循环引用。

![工作表 → 工作表 2 → :: · 表格 → 表格 1 → :: · 范围 → C2:C8 → SUM](./assets/diagram.svg)

4. 在真正的表头单元格中设置唯一名称，即可使用 `=SUM(收入)`。若多个表格有相同标签，点按目标来源可插入带表名的引用。

5. 在`Numbers 表格 > 设置 > 通用`的单元格引用设置中，用**将表头名称用作标签**切换引用显示方式。此设置适用于各电子表格。
