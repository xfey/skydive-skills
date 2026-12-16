---
name: numbers-autofill
title: "自动填充控制柄与序列规律"
description: "用键盘延伸公式、复制格式，或按两个起始值推算序列。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["自动填充", "序列", "相对引用"]
sources:
  - title: "在 Mac 上的 Numbers 表格中自动填充单元格 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/autofill-cells-tan0e1129cf6/mac"
  - title: "Mac 上 Numbers 表格的键盘快捷键 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tana45192591/mac"
  - title: "在 Mac 上的 Numbers 表格中使用表格单元格中的数据计算值 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/calculate-values-using-data-in-table-cells-tan727173a8/15.4/mac/1.0"
---

# 自动填充控制柄与序列规律

用键盘延伸公式、复制格式，或按两个起始值推算序列。

1. 选中正文单元格，将指针移到选区边框上。把黄色圆点拖过相邻单元格，即可复制值或公式及格式。

2. 要延伸规律，先在两个相邻正文单元格输入 2 和 5。选中两格再拖移，即可得到 8、11 等。

3. 按 `⌘\` 开启自动填充模式。用方向键扩展黄色边框，再按 Return。

![起始值 → 2 · 5 → 步长 +3 · 控制柄 → 向下拖移 → 8 · 11 · 公式 → =B2×2 → =B3×2](./assets/diagram.svg)

4. 按 `⌥⌘\` 从上一行填充，按 `⌃⌘\` 从前一列填充。目标区域原有内容会被覆盖，批注不会复制。

5. 相对引用会随每个副本移动。在公式编辑器中点按引用旁的三角形，保留需要固定的行或列。
