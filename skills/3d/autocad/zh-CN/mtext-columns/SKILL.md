---
name: autocad-mtext-columns
title: "多行文字分栏与堆叠分数"
description: "控制同一文字对象的段落流向、栏高与分数分隔符。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["堆叠特性", "MTEXT", "MT", "MTEXTCOLUMN"]
sources:
  - title: "AutoCAD · MTEXT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-E6BCE05D-B9E3-4875-BBBC-29134EA6FD51.htm"
  - title: "AutoCAD · MTEXTCOLUMN（系统变量）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-188C7F13-7046-436E-9F4E-6E05984456E8.htm"
  - title: "AutoCAD · 栏菜单"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-6DF5368A-5F2F-44BE-8B80-F35FFEF80204.htm"
  - title: "AutoCAD · “堆叠特性”对话框"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-9E737D61-58ED-4FB0-8E54-1B692D925637.htm"
  - title: "AutoCAD for Mac · MTEXT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-E6BCE05D-B9E3-4875-BBBC-29134EA6FD51.htm"
---

# 多行文字分栏与堆叠分数

`MTEXT`（`MT`，Mac **Draw → Text → Multiline Text**）指定两个角点。框宽控制折行。双击对象重新进入编辑器。

- **文字编辑器 → 栏 → 静态栏**固定栏数。设置栏宽、栏间距与高度。Windows 用 **Alt+Enter** 插入分栏符。

- **动态栏**随文字流增减栏。`MTEXTCOLUMN` 控制新对象默认设置，0 不分栏，1 自动高度，2 手动高度。

![静态 / 双栏 · 动态 / 重排 · 堆叠 / 斜线与 #](./assets/controls.svg)

- 输入 `1/2` 表示水平分数，`1#2` 表示斜分数，`+0.1^-0.2` 表示无分隔线堆叠。选中表达式并选**堆叠**。

- 右击堆叠文字 → **堆叠特性**可改上下数值、样式、位置及相对字号。**取消堆叠**恢复行内字符。
