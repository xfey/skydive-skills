---
name: autocad-table-formulas
title: "表格样式、公式与单元引用"
description: "计算区域汇总，控制复制公式时的地址变化。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["单元公式", "TABLE", "TB", "TS", "TABLESTYLE", "B3", "B4"]
sources:
  - title: "AutoCAD · TABLE（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-367470A6-6E6E-4181-9E53-9B0EC88F50DC.htm"
  - title: "AutoCAD · TABLESTYLE（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-64621CE7-B7A2-42CD-897F-67ABE475D684.htm"
  - title: "AutoCAD · 关于使用表格单元中的公式"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-505EF5BB-5347-43DA-91A6-03141A9134C8.htm"
  - title: "AutoCAD for Mac · About Using Formulas in Table Cells"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-7525DF79-61DA-4FCF-9383-7CA4D4DDF298.htm"
  - title: "AutoCAD for Mac · TABLE (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-367470A6-6E6E-4181-9E53-9B0EC88F50DC.htm"
---

# 表格样式、公式与单元引用

`TABLE`（`TB`）（Mac **Draw → Table**）→ **从空表格开始**设置行、列及插入位置。`TABLESTYLE`（`TS`）定义标题、表头与数据单元格式。

- 选中单元用**表格单元 → 公式**，或双击输入以 `=` 开头的表达式。列用字母，行用数字，首格为 A1。

- `=B3*C3` 将两格相乘。`=SUM(D3:D6)` 汇总含首尾的范围。合并单元采用左上角地址。

![输入 / B × C · 复制 / 下一行 · 求和 / D3:D4](./assets/controls.svg)

- **求和**、**平均值**与**计数**忽略空白及非数值单元。普通算术遇到这类输入可能返回 `#`。单位标签与数值分开。

- 向下复制时 `B3` 变为 `B4`。`$B3` 锁列，`B$3` 锁行，`$B$3` 固定行列。拖动自动填充夹点延伸序列。
