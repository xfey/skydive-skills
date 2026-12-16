---
name: excel-protect-input-cells
title: "保护工作表：解锁输入区域与隐藏公式"
description: "设置锁定和隐藏属性，限制可选区域，保留允许编辑的单元格。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [保护工作表, 锁定, 隐藏, 录入区域]
sources:
  - title: "保护工作表 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/protect-a-worksheet"
  - title: "Excel 锁定单元格 - 懒人Excel"
    url: "https://www.lanrenexcel.com/excel-lock-cell/"
  - title: "Protect a Sheet in Excel - Made Simple"
    url: "https://www.excel-easy.com/examples/protect-sheet.html"
---

# 保护工作表：解锁输入区域与隐藏公式

**锁定** 和 **隐藏** 在保护工作表后才生效。示例中 A 列为编号、B 列为常数、C 列开放录入、D 列为公式。单元格默认锁定。

1. D2 输入 `=B2*C2`，填充到 D100。选中 C2:C100，按 Cmd+1（Windows 用 Ctrl+1）。

2. 在 **保护** 选项卡取消勾选 **锁定**。给解锁区加浅色填充，标明录入位置。
3. 选 D2:D100，重新打开 **设置单元格格式 > 保护**。保留 **锁定**，勾选 **隐藏**，使编辑栏不显示公式。

![仅解锁的输入区允许编辑](./assets/protect-input-cells.svg)

4. 选 `审阅 > 保护工作表`。允许 **选定未锁定的单元格**，取消 **选定锁定的单元格**。按需设置密码并确认。

5. 按 Tab 在输入区内移动。需修改公式时选 `审阅 > 撤销工作表保护`。工作表保护限制编辑，不提供文件加密。
