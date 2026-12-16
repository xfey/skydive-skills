---
name: numbers-excel-exchange
title: "Excel 导入与工作表映射"
description: "将多张 Numbers 表格映射到 Excel 工作表，把不兼容的结果保留为值。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["Excel", "XLSX", "导出为", "工作表"]
sources:
  - title: "在 Mac 上将 Excel 或文本文件导入到 Numbers 表格 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan9f3c54bdc/mac"
  - title: "在 Mac 上的 Numbers 表格中导出为其他文件格式 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan3b922d4ad/mac"
  - title: "在 Mac 上的 Numbers 表格中创建表格快照 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tandce4782b0/mac"
---

# Excel 导入与工作表映射

将多张 Numbers 表格映射到 Excel 工作表，把不兼容的结果保留为值。

1. 选取`文件 > 打开`（⌘O）选择 Excel 工作簿，或将 .xlsx 文件拖到 Numbers 表格。转换提示会指出受影响的公式、字体或图表。

2. 要导回 Excel，选取`文件 > 导出为 > Excel`。保留 .numbers 文件，便于继续编辑控制、分类及自由布局。

3. 选择每个工作表对应一张 Excel 工作表，可将相邻表格放在一起。Excel 每张工作表使用统一网格，独立列宽或重叠对象的布局可能发生变化。

![Numbers 表格 → 1 张工作表 → 3 个表格 · 按工作表 → 1 张工作表 → A · B · C · 按表格 → 3 张工作表 → 可加摘要页](./assets/diagram.svg)

4. 选择每个表格对应一张 Excel 工作表可分开网格。可另加含各表链接的摘要工作表。三个表格会生成三张数据工作表，另可附加索引页。

5. 若有功能无法往返保留，可在工作表副本上用`编辑 > 拷贝快照`保留可见结果，或以 ⇧⌘V 粘贴已拷贝的公式值。静态副本不再动态重算或保留交互行为。
