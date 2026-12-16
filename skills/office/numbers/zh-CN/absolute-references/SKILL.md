---
name: numbers-absolute-references
title: "保留行和列引用"
description: "控制向下或横向填充公式时随位置变化的坐标。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["保留行", "保留列", "绝对引用"]
sources:
  - title: "在 Mac 上的 Numbers 表格中使用表格单元格中的数据计算值 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/calculate-values-using-data-in-table-cells-tan727173a8/15.4/mac/1.0"
  - title: "Mac 上 Numbers 表格的键盘快捷键 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tana45192591/mac"
  - title: "在 Mac 上的 Numbers 表格中自动填充单元格 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/autofill-cells-tan0e1129cf6/mac"
---

# 保留行和列引用

控制向下或横向填充公式时随位置变化的坐标。

1. 连按公式，点按彩色引用符号上的三角形。对范围的各端分别选择**保留行**或**保留列**。

2. 美元符号在拷贝时固定紧随其后的坐标。向右一列、向下一行后，`B2` 变为 `C3`，`$B$2` 保持不变。

3. 同样移动时，`B$2` 变为 `C$2`，`$B2` 变为 `$B3`。用 `=$A2*B$1` 可交叉引用左列与顶部一行的系数。

![相对引用 → B2 → C3 · 保留行 → B$2 → C$2 · 行列均保留 → $B$2 → $B$2](./assets/diagram.svg)

4. 在编辑器中选中引用，按 ⌘K 或 ⇧⌘K 正向或反向切换组合。对范围首尾地址可用 ⌥⌘K 或 ⌥⇧⌘K。

5. 要计算累计值，在 C2 输入 `=SUM($B$2:B2)`。向下拖移黄色自动填充控制柄，C3 即会汇总 B2 至 B3。
