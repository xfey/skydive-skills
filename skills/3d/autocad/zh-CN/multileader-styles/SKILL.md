---
name: autocad-multileader-styles
title: "多重引线样式、基线与分支"
description: "控制箭头、基线间隙与共用注释的多个指向。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["多重引线样式", "MLEADER", "MLS", "MLD", "MLE", "MLEADERSTYLE", "MLEADEREDIT"]
sources:
  - title: "AutoCAD · MLEADER（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-764DA12B-1280-4D1A-8673-F9F8A136CB83.htm"
  - title: "AutoCAD · MLEADERSTYLE（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-9435FC8D-7811-4C12-A9D7-7FCEF7A149A4.htm"
  - title: "AutoCAD · “修改多重引线样式”对话框"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-9A26BE7C-34BC-4E84-AD0B-67C320C9DD77.htm"
  - title: "AutoCAD · MLEADEREDIT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-9B157447-A952-42A2-AF68-98CC7B6F12FD.htm"
  - title: "AutoCAD for Mac · MLEADER (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-764DA12B-1280-4D1A-8673-F9F8A136CB83.htm"
---

# 多重引线样式、基线与分支

`MLEADERSTYLE`（`MLS`）打开**多重引线样式管理器**。新建或修改样式后**置为当前**，再运行 `MLEADER`（Mac **Dimension → Multileader**）。

- **引线格式**选择直线或样条曲线引线、线特性及箭头类型与大小。

- **引线结构**限制点数和线段角度。启用水平基线并设置距离。选择注释性大小或固定比例。

![箭头与基线 · 共用注释 · 块内容](./assets/controls.svg)

- **内容**选择多行文字或块。文字可设左右附着点和基线间隙，块可设源块与比例。

- `MLEADER`（`MLD`）可从箭头、基线或内容开始。指定其余点并结束编辑器，生成一个对象。

- `MLEADEREDIT`（`MLE`） → **添加引线**为同一内容增加箭头。**删除引线**去掉选定分支。
