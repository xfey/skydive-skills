---
name: excel-grouped-sheet-formulas
title: "工作表组合：跨表同步填充公式与设置格式"
description: "组合相邻或不相邻的工作表，同步编辑相同位置并保留各表的相对引用。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [工作表组合, 取消组合工作表, 批量公式, 月报模板]
sources:
  - title: "分组工作表 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/group-worksheets"
  - title: "Group Worksheets in Excel - Complete Tutorial"
    url: "https://www.excel-easy.com/examples/group-worksheets.html"
---

# 工作表组合：跨表同步填充公式与设置格式

组合工作表后，同一位置的编辑会同步到所有选中的工作表。示例中三张表的布局相同，B:C 为输入列，D2:D50 为计算区域。

1. 单击一月标签，按住 Shift 单击三月，选中其间的全部工作表。不相邻的标签用 Cmd 单击（Windows 用 Ctrl 单击）。

2. 编辑前核对高亮的标签。组合中输入的值或公式会覆盖每张选中表的同一位置。
3. D1 输入 **金额**，D2 输入 `=B2*C2`。选 D2:D50，点 `开始 > 填充 > 向下`。公式分别引用各表自己的数据。

![相同的相对公式引用各表本地输入值](./assets/grouped-sheet-formulas.svg)

4. 按 Cmd+1（Windows 用 Ctrl+1），选 **数值**，设两位小数。格式同步到各表，底层数值保持不变。

5. 右键任一选中标签，选 **取消组合工作表**。切换月份可看到相同的 D2 公式算出不同金额。
