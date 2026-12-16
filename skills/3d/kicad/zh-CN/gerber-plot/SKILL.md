---
name: kicad-gerber-plot
title: "Gerber 光绘层、X2 属性与作业文件"
description: "生成坐标对齐的铜层、阻焊、丝印和板框光绘文件。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "Gerber X2", "光绘", ".gbrjob", "制造输出"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 制造输出和绘图"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#制造输出和绘图"
  - title: "KiCad 9.0 · PCB 编辑器 · 绘图选项"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#绘图选项"
  - title: "KiCad 9.0 · PCB 编辑器 · Gerber 选项"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#gerber_选项"
---

# Gerber 光绘层、X2 属性与作业文件

在 PCB 编辑器按 **B** 重填，打开**文件 → 绘制**并选择 **Gerber**。为本次电路板版本指定单独的输出目录。

- 选择已用**铜层**、所需两面的阻焊与丝印，以及 `Edge.Cuts`。钢网光绘另选锡膏层。制造文件不包含图框。

- **绘制原点**应与钻孔一致。两者统一使用绝对原点或钻孔/定位文件原点。启用**剔除阻焊开窗中的丝印**可裁掉开窗处的标记。

![选择层、共同原点、Gerber 文件](./assets/controls.svg)

- **X2** 可为兼容的 CAM 工具传递属性。按接收方要求选择标准 `.gbr` 或 Protel 风格扩展名。

- 单击**绘制**输出各层。可选 `.gbrjob` 描述文件集与叠层。钻孔单独生成。过孔盖油从 8.0 的绘制设置移至 9.0 电路板配置。
