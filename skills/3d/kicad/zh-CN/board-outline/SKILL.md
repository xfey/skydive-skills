---
name: kicad-board-outline
title: "闭合 Edge.Cuts 板框与导入铣槽"
description: "用原生图形或机械 DXF、SVG 数据构建有效板框。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "Edge.Cuts", "板框", "DXF", "挖空"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 电路板边框 (Edge Cuts)"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#board-outlines"
  - title: "KiCad 9.0 · PCB 编辑器 · 导入矢量图形"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#importing_vector_graphics"
  - title: "KiCad 9.0 · PCB 编辑器 · 清理图形"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#cleaning_up_graphics"
---

# 闭合 Edge.Cuts 板框与导入铣槽

在 PCB 编辑器激活 **Edge.Cuts**，绘制线段、圆弧、矩形或圆。图形中心线定义加工轮廓。

- 按 **⌘⇧F**（Windows/Linux 为 **Ctrl+Shift+F**）使用**文件 → 导入 → 图形**载入 DXF 或 SVG。定位前设置单位、比例与目标层。

- **闭合环路**要求端点重合。粗线可能遮住缺口。用 **E** 检查端点并移除重复或相交的边。

![端点缺口、闭合轮廓、内部挖空](./assets/controls.svg)

- **内部闭环**定义贯穿板的挖空。尺寸及辅助线放到文档层，避免被当成额外板边。

- 用**工具 → 清理图形**修补微小断口。核对拟连接的位置，再运行 DRC 并在 3D 查看器检查挖空。
