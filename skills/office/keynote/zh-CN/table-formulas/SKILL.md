---
name: keynote-table-formulas
title: "表格公式与绝对单元格引用"
description: "用范围计算，固定行列引用，或仅粘贴计算结果。"
app: keynote
app_name: "Apple Keynote"
app_version: "15+"
category: office
lang: zh-CN
os: [macos]
tags: ["公式编辑器", "保留行", "保留列", "函数浏览器"]
sources:
  - title: "在 Mac 上的 Keynote 讲演中使用表格单元格中的数据计算值 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/keynote/tanfb0588a84/15.4/mac/1.0"
  - title: "Mac 上 Keynote 讲演的键盘快捷键 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/keynote/tanfde4a3e6d/16.0/mac/1.0"
---

# 表格公式与绝对单元格引用

用范围计算，固定行列引用，或仅粘贴计算结果。

1. 选中结果单元格，键入 `=` 打开公式编辑器。完整公式可写成 `=SUM(B2:B5)`，也可在函数浏览器连按函数。

2. 点按单元格或拖过范围插入引用。比较式 `=A2>B2` 返回布尔值。

3. 点按引用符号上的三角形，选**保留行**或**保留列**。复制 `B$2` 时行号固定，`$B$2` 则固定行列。

![范围（B2:B5），保留行（B$2），结果（⇧⌘V）](./assets/diagram.svg)

4. 选中引用，按 ⌘K 或 ⇧⌘K 循环切换模式。按 ⇧⌥ 加方向键可扩大或缩小范围。

5. 按 Return 提交，Esc 取消，⌥Return 重新打开公式。拷贝结果单元格后，在目标处按 ⇧⌘V 只粘贴数值。
