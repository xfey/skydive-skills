---
name: numbers-merge-cells
title: "合并、取消合并与单元格地址"
description: "判断合并对数据类型、填充和公式范围的影响。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["合并单元格", "取消合并单元格", "单元格引用"]
sources:
  - title: "在 Mac 上的 Numbers 表格中合并或取消合并单元格 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan834b645e7/mac"
  - title: "在 Mac 上的 Numbers 表格中添加或移除行和列 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan504013a74/mac"
  - title: "Mac 上 Numbers 表格的键盘快捷键 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tana45192591/mac"
---

# 合并、取消合并与单元格地址

判断合并对数据类型、填充和公式范围的影响。

1. 选中相邻单元格，按住 ⌃ 点按并选取**合并单元格**（⌃⌘M）。选择范围须在表头或正文等同一区域内。选中整行或整列时命令不可用。

2. 只有一个单元格有内容时，会保留其内容和格式。多个单元格有内容时，内容均保留，但带格式的数字、日期和货币会转换为文本。

3. 左上角单元格的填充色会覆盖整个合并区域。公式直接引用合并单元格时使用该角的地址。

![相邻单元格 → B2 · C2 → 12 · 18 · 合并 → B2 → 文本 · 取消合并 → B2 · C2 → 文本 · ∅](./assets/diagram.svg)

4. 公式范围须包含整个合并区域。跨过范围边界的合并可能导致公式出错，或使相交的列无法隐藏。

5. 按住 ⌃ 点按并选取**取消合并单元格**（⌃⇧⌘M），可拆开原先合并的区域。所有内容留在左上角，还原的各单元格沿用合并后的格式。
