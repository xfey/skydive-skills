---
name: autocad-pdf-import
title: "PDF 几何输入与 SHX 文字识别"
description: "转换页面矢量，将笔画文字识别为可编辑的多行文字。"
app: autocad
app_name: "Autodesk AutoCAD"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["SHX 文字", "PDFIMPORT", "PDFSHXTEXT", "TXT2MTXT"]
sources:
  - title: "AutoCAD · PDFIMPORT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-02D97F82-47EC-4EE8-9429-E9CF6198EF34.htm"
  - title: "AutoCAD · PDFSHXTEXT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-A0F80ABD-0F1C-47FB-B7E3-E4C699DAEE83.htm"
  - title: "AutoCAD · TXT2MTXT（命令）"
    url: "https://help.autodesk.com/cloudhelp/2026/CHS/AutoCAD-Core/files/GUID-1E68C8B2-520F-4084-BD20-51DC4A32A7E5.htm"
  - title: "AutoCAD for Mac · PDFIMPORT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-69BFD177-438C-446C-AAFB-0754B71FBB72.htm"
  - title: "AutoCAD for Mac · PDFSHXTEXT (Command)"
    url: "https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-MAC-Core/files/GUID-E9B1E2DE-6623-46FD-9B5A-E32B70F7CD75.htm"
---

# PDF 几何输入与 SHX 文字识别

`PDFIMPORT` 位于**插入 → 输入 → PDF 输入**。可选**文件**或已有参考底图。对底图指定区域后选择保留、拆离或卸载。

- 选页面并按需启用矢量几何图形、实体填充、TrueType 文字和光栅图像。扫描件仍是光栅，标注可能拆成线段与文字。

- 选择 PDF 图层、对象图层或当前层。**合并直线和圆弧段**减少碎段。需直接编辑时取消**作为块输入**。

![SHX / 笔画 · 匹配 / 字形 · 多行文字 / 可编辑](./assets/controls.svg)

- `PDFSHXTEXT`（Mac **Drafting → Text → Recognize SHX Text**）将输入的笔画与 SHX 字体匹配。用**设置**优先匹配可能的字体并调整识别阈值。

- 只选文字笔画。高亮的匹配项转换为多行文字。不支持亚洲语言大字体。核对易混字符，再用 `TXT2MTXT` 合并各行。
