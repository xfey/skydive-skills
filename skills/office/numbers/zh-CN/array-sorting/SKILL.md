---
name: numbers-array-sorting
title: "SORT 与 SORTBY 数组排序"
description: "按内部列、外部键或多个次级条件生成排序副本。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["SORT", "SORTBY", "动态数组"]
sources:
  - title: "SORT 函数 · 公式与函数帮助 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/functions/ffaaecdc7c41/web"
  - title: "SORTBY 函数 · 公式与函数帮助 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/functions/ffa929c15848/web"
  - title: "Mac 版 Numbers 表格的新功能 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan700f60676/mac"
---

# SORT 与 SORTBY 数组排序

按内部列、外部键或多个次级条件生成排序副本。

1. 在 Numbers 表格 14.4 或更高版本的空白区域输入 `=SORT(A2:C20,3,-1)`。返回按第三列排序的整行，来源位置保持不变。

2. 排序索引从所选数组内部的 1 开始计数。顺序 1 为升序，−1 为降序。数组应排除标题单元格。

3. 第四个参数默认为 FALSE，表示对行排序。`=SORT(B2:G4,2,1,TRUE)` 按该区域第二行重新排列各列。

![来源 → A · B · C → 5 · 8 · 5 · 排序键 → 分数 ↓ → 名称 ↑ · 结果 → B · A · C → 8 · 5 · 5](./assets/diagram.svg)

4. 独立排序键可选 **SORTBY**。`=SORTBY(A2:B20,C2:C20,-1,A2:A20,1)` 先按 C 降序，同值再按 A 升序。结果不含 C。

5. 各排序键长度应与来源一致。用起始地址加 `#` 引用返回区域，如 `E2#`，使后续引用范围保持同步。
