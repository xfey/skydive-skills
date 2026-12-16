---
name: numbers-formula-results
title: "比较数值与粘贴公式结果"
description: "将比较结果表示为布尔值，再把计算结果固定为可复用的数值。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["比较运算符", "IF", "粘贴公式结果"]
sources:
  - title: "在 Mac 上的 Numbers 表格中使用表格单元格中的数据计算值 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/calculate-values-using-data-in-table-cells-tan727173a8/15.4/mac/1.0"
  - title: "在 Mac 上的 Numbers 表格中拷贝、移动或删除单元格内容 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/copy-move-or-delete-cell-content-tan90d4d2a40/mac"
  - title: "Mac 上 Numbers 表格的键盘快捷键 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tana45192591/mac"
---

# 比较数值与粘贴公式结果

将比较结果表示为布尔值，再把计算结果固定为可复用的数值。

1. 选中结果单元格并键入 `=`。点按第一个操作数，键入比较运算符，再点按第二个单元格并按 Return。

2. 用 `=B2=C2` 判断相等，用 `=B2<>C2` 判断不等。还可使用 `>`、`>=`、`<` 和 `<=`。比较返回 TRUE 或 FALSE。

3. 若需返回数字，可写成 `=IF(B2>=C2,B2-C2,0)`。第一个参数决定采用后面两个表达式中的哪一个。

![输入 → B2 · C2 → 12 · 10 · 公式 → =B2 ≥ C2 → TRUE · ⇧⌘V → TRUE → 静态值](./assets/diagram.svg)

4. 选中计算单元格按 ⌘C，点按目标位置并选取`编辑 > 粘贴公式结果`（⇧⌘V）。粘贴的值不再随输入更新。

5. 粘贴回原区域会替换公式。若要保留另一份动态计算，使用普通的 ⌘V，相对引用会按目标位置调整。
