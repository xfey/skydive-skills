---
name: fusion-drawing-parts-list
title: "明细表层级、引出序号与图纸导出"
description: "将明细表与部件视图关联，选择图纸输出 PDF 或导出 DWG 工程图。"
app: fusion
app_name: "Autodesk Fusion"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["明细表", "引出序号", "PDF", "DWG"]
sources:
  - title: "Autodesk Fusion · 创建明细表"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Drawing/files/DWG-CREATE-PARTS-LIST.htm"
  - title: "Autodesk Fusion · 创建引出序号"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Drawing/files/DWG-CREATE-BALLOON.htm"
  - title: "Autodesk Fusion · 导出为 PDF"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Drawing/files/DWG-EXPORT-PDF.htm"
  - title: "Autodesk Fusion · 导出为 DWG"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-Drawing/files/DWG-EXPORT-DWG.htm"
  - title: "Autodesk Fusion · Fusion 键盘快捷键参考"
    url: "https://help.autodesk.com/cloudhelp/CHS/Fusion-GetStarted/files/GUID-F0491540-0324-470A-B651-2238D0EFAC30.htm"
---

# 明细表层级、引出序号与图纸导出

在**工程图 → 表格 → 明细表**中选择提供 BOM 数据的部件视图，再在图纸上定位表格。

- **结构**选**第一级别**只列直接子级，**所有级别**包括嵌套零部件。双击表格可改表格方向、质量单位或精度。

- 放置明细表时关联视图会自动添加引出序号。要补充标注，按 **B** 调用**表格 → 引出序号**，选零部件边并放置引线。编号对应项目行。

![从零部件到图纸](./assets/controls.svg)

- **导出 → 导出 PDF**可指定当前图纸、选定图纸、范围或所有图纸。用**线宽**保留打印线宽。

- CAD 图纸用**导出 → 导出 DWG**，选择**简化的 DWG** 或 **AutoCAD DWG**。Fusion 按 DWG 2013 格式保存。
