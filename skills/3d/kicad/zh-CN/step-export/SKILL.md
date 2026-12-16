---
name: kicad-step-export
title: "STEP 板体、器件与导体导出"
description: "向机械设计交付电路板组件时控制模型内容和机械原点。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "STEP", "3D 导出", "导体层", "模型替换"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 3D 模型导出"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#_3d-export"
  - title: "KiCad 9.0 · PCB 编辑器 · 导体选项"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#conductor_options"
  - title: "KiCad 9.0 · PCB 编辑器 · 其他选项"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#other_options"
---

# STEP 板体、器件与导体导出

在 PCB 编辑器打开**文件 → 导出 → STEP / GLB / BREP / XAO / PLY / STL**，选择 STEP。板体几何取自 `Edge.Cuts` 与叠层厚度。

- **板体**导出基板。按需切出过孔、包含器件本体，另行筛除 DNP 或类型未指定的器件。

- **替换同名模型**会为 WRL 引用寻找同名 STEP 文件。找不到替代文件时可能缺少器件。

![板体、器件、机械原点](./assets/controls.svg)

- **导体**可包含焊盘、走线、过孔、填充区和内层。融合相交形状会延长导出时间。检查外壳时可省略不需要的铜箔。

- 在**坐标**中设置装配基准。板框无法闭合时先用 DRC 检查端点，再考虑增大连接容差。
