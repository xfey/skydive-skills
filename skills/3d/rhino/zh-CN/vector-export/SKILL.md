---
name: rhino-vector-export
title: "DWG 与 DXF 导出配置、AI 比例和 SVG 输出"
description: "传递平面 CAD 曲线或定比矢量图，避免重复套用出图比例。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["Make2D", "Export", "DWG", "DXF", "AI", "SVG", "缩放比"]
sources:
  - title: "McNeel · Rhino 8 · AutoCAD (.dwg, .dxf) 导入/导出"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/fileio/autocad_dwg_dxf_import_export.htm"
  - title: "McNeel · Rhino 8 · Adobe Illustrator (.ai) 导入/导出"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/fileio/ai_ai_import_export.htm"
  - title: "McNeel · Rhino 8 · Scalable Vector Graphics (.svg) 导入/导出"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/fileio/scalable%20vector%20graphics_svg_import_export.htm"
  - title: "McNeel · Rhino 8 · Export"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/export.htm"
  - title: "McNeel · Rhino 8 · Make2D"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/make2d.htm"
---

# DWG 与 DXF 导出配置、AI 比例和 SVG 输出

需要投影边线时先用**建立 2D 图面** `_Make2D`，再用**文件 → 导出选取的物件** `_Export`。现有平面轮廓可直接选取。

- **DWG/DXF** 选择目标版本与**导出配置**。**标准**保留支持的曲线类型，**多重直线**将曲线离散为折线，**直线**输出独立线段，**实体**供相容的实体交换。

- **AI** 在平行工作视窗用**维持模型比例**指定模型与纸面单位。透视图只能**截取目前的视图**。选择 RGB 或 CMYK，并决定剖面线是否以单一颜色填满。

![DWG 与 DXF 导出配置、AI 比例和 SVG 输出 · DWG / DXF / AI · 1∶20 / SVG · 图纸配置](./assets/controls.svg)

- **SVG** 选**向量输出**，在**视图与输出缩放比**指定工作视窗范围，或使用图纸配置页面大小。输出颜色可用打印颜色、显示颜色或黑白。

- 1000 毫米曲线按 1∶20 输出后应为 50 毫米。若图纸子视图已经设为 1∶20，整张图纸就按 1∶1 导出。
