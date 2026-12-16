---
name: libreoffice-calc-sheet-protection
title: "可编辑单元格与工作表保护"
description: "区分单元格锁定、隐藏公式和工作簿结构保护。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "单元格保护", "保护工作表", "电子表格结构"]
sources:
  - title: "保护单元格不被修改"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/cell_protect.html"
  - title: "取消单元格保护"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/cell_unprotect.html"
---

# 可编辑单元格与工作表保护

选中允许输入的单元格，打开`格式 > 单元格 > 单元格保护`。

1. 取消输入区域的**受保护的**选项。其他单元格保留默认保护标记。

2. 计算单元格保留保护，还可选**隐藏公式**，只显示结果。

![输入格 · 公式格 · 保护工作表](./assets/calc-sheet-protection.svg)

3. 执行`工具 > 保护工作表`并设置允许的操作，此时单元格保护标记才生效。可设密码限制解除保护。

4. `工具 > 保护电子表格结构`另行限制工作表的插入、删除等操作。两者都不会加密文件。
