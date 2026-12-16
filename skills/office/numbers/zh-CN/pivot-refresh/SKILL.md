---
name: numbers-pivot-refresh
title: "刷新、追溯来源行与拷贝快照"
description: "区分重新计算的数据透视表、单个值背后的记录和带格式的静态副本。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["刷新", "为源数据创建表格", "拷贝快照"]
sources:
  - title: "在 Mac 上的 Numbers 表格中刷新数据透视表 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tanaac8c7972/mac"
  - title: "在 Mac 上的 Numbers 表格中查看数据透视表中值的源数据 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan5420e3caa/mac"
  - title: "在 Mac 上的 Numbers 表格中创建表格快照 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tandce4782b0/mac"
---

# 刷新、追溯来源行与拷贝快照

区分重新计算的数据透视表、单个值背后的记录和带格式的静态副本。

1. 编辑源记录后选中数据透视表，点按`整理 > 透视选项 > 刷新`。边栏也会显示上次刷新时间。

2. 刷新读取已指定的来源。若新增记录位于所选来源范围之外，先扩展该范围，再刷新。

3. 要查看某项汇总，按住 ⌃ 点按有值的单元格，选取**为源数据创建表格**。同一工作表会新增一张包含标题和相关来源行的表格。

![刷新 → 来源 → 透视表 → 更新合计 · 追溯 → 单个值 → 来源行 · 快照 → 可见单元格 → 静态表格](./assets/diagram.svg)

4. 要保留当前透视结果，展开所需明细，选择整张表格并选取`编辑 > 拷贝快照`。点按工作表空白处后按 ⌘V。

5. 快照保留格式和可见值，移除隐藏行列、展开控制、类别与公式。可独立更改标签，后续刷新不会影响快照。
