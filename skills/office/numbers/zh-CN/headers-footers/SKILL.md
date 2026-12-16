---
name: numbers-headers-footers
title: "表头行、表头列与表尾合计"
description: "把边缘单元格设为标签，滚动时冻结表头，让合计随正文列扩展。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["表头与表尾", "冻结表头行", "SUM", "表头列"]
sources:
  - title: "在 Mac 上的 Numbers 表格中添加或移除行和列 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan504013a74/mac"
  - title: "在 Mac 上的 Numbers 表格中使用表格单元格中的数据计算值 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/calculate-values-using-data-in-table-cells-tan727173a8/15.4/mac/1.0"
  - title: "在 Mac 上的 Numbers 表格中打印电子表格 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan0f8a5f969/mac"
---

# 表头行、表头列与表尾合计

把边缘单元格设为标签，滚动时冻结表头，让合计随正文列扩展。

1. 点按表格，打开`格式 > 表格 > 表头与表尾`。分别设定表头列、表头行和表尾行的数量，每项可设为 0 至 5。

2. 增加数量会直接转换现有边缘单元格。如果首行仍应属于正文，先在数据上方插入空行。

3. 在 B 列表头键入列名。在表尾输入 `=SUM(B)`，或用唯一表头名称，如 `=SUM(金额)`。整列引用汇总正文值。

![表头 → 金额 → 冻结 · 正文 → 12 + 18 → + 5 · 表尾 → SUM(B) → 30 → 35](./assets/diagram.svg)

4. 在表尾上方插入正文行，合计范围随之扩展。若使用 `B2:B8` 等固定范围，末端之外的新数据可能漏算。

5. 在相应弹出式菜单中选取**冻结表头行**或**冻结表头列**。要在纸张上重复显示表头，另用打印设置。
