---
name: libreoffice-calc-array-formulas
title: "数组结果与矩阵输入"
description: "输入多单元格公式，为 FILTER 结果分配范围并整体编辑矩阵。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "数组公式", "矩阵输入", "FILTER"]
sources:
  - title: "输入矩阵公式"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/matrixformula.html"
  - title: "矩阵函数"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/04060107.html"
  - title: "FILTER function"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/01/func_filter.html"
---

# 数组结果与矩阵输入

用`插入 > 函数`打开向导，也可在公式栏输入。公式返回多个单元格时可使用矩阵输入，包括从动态数组工作簿导入的函数。

1. 已知结果大小时先选目标区域。例如 `=TRANSPOSE(A1:C2)` 需要三行两列。

2. 按 `⌘⇧Return`（`Ctrl+Shift+Enter`）确认。矩阵公式外的大括号由 Calc 显示，无需手动输入。

![源区域 · TRANSPOSE · 结果](./assets/calc-array-formulas.svg)

3. 结果大小由数据决定时，从右侧和下方留空的单元格输入 `=FILTER(A2:B20;B2:B20>0;"")`。矩阵输入可确定初始结果大小。

4. 固定矩阵不会像动态溢出区域那样自动调整大小。用数字小键盘的除号按 `⌘/`（`Ctrl+/`）选中整个结果。所需尺寸变化时重新输入。
