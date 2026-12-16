---
name: numbers-pivot-source
title: "数据透视表来源范围与工作表位置"
description: "选择整表或所选单元格作为来源，将结果放到新工作表或当前工作表。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["创建数据透视表", "来源范围", "基于当前工作表"]
sources:
  - title: "在 Mac 上的 Numbers 表格中创建数据透视表 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/create-a-pivot-table-tan7f62056cf/mac"
  - title: "在 Mac 上的 Numbers 表格中添加和排列数据透视表数据 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tanab792c2e4/mac"
  - title: "在 Mac 上的 Numbers 表格中刷新数据透视表 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tanaac8c7972/mac"
---

# 数据透视表来源范围与工作表位置

选择整表或所选单元格作为来源，将结果放到新工作表或当前工作表。

1. 选择源表格或矩形范围，在菜单栏中选取`整理 > 创建数据透视表`。至少包含一个有数据的正文单元格，避免跨相邻行合并单元格。

2. 选取**基于新工作表**可为扩展留出空间，选取**基于当前工作表**可让结果与来源并排。这两个选项使用整张表格。

3. 使用有限区域时，选取**基于新工作表上的所选单元格**或**基于当前工作表上的所选单元格**。纳入字段标题，来源范围之后仍可修改。

![输入 → 整表 → A1:D80 · 范围 → 所选区域 → A1:C40 · 位置 → 当前 · 新建 → 数据透视表](./assets/diagram.svg)

4. 工具栏的**数据透视表**按钮可用整表在新工作表上快速创建。初始数据透视表尚未指定字段，因此显示为空。

5. 打开`整理 > 透视选项`，将标签拖到**行**，将度量拖到**值**。修改来源后点按**刷新**重新计算。
