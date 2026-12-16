---
name: libreoffice-calc-dependent-lists
title: "用 INDIRECT 建立联动下拉列表"
description: "将上级选项解析成命名区域，为各行提供对应列表。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "联动下拉列表", "命名区域", "INDIRECT"]
sources:
  - title: "条件"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/12120100.html"
  - title: "命名单元格"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/value_with_name.html"
  - title: "电子表格函数"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/04060109.html"
---

# 用 INDIRECT 建立联动下拉列表

用`工作表 > 命名区域与表达式 > 定义`为每组建立命名区域，名称可用 `Group_A` 和 `Group_B`。

1. 在 A2 用`数据 > 数据有效性`列出完全一致的名称。每个名称应指向一列或一行选项。

2. 在 B2 选择**单元格区域**，来源填 `INDIRECT($A2)`，启用选择列表。

![A2 · 来源 · B2](./assets/calc-dependent-lists.svg)

3. 向下复制 B2。固定列保证上级位于 A 列，相对行会依次变为 A3、A4 等。

4. 更改 A2 会更新选项，但不会清空 B2 的旧值。切换分组后可清除旧值或重新检查有效性。
