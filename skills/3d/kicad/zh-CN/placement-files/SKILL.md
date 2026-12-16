---
name: kicad-placement-files
title: "贴片坐标、板面与旋转角度"
description: "按约定基准导出贴装数据，明确排除无需装配的器件。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "元件定位文件", ".pos", "贴片坐标", "Gerber X3"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 元件拾放文件"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#元件拾放文件"
  - title: "KiCad 9.0 · PCB 编辑器 · 封装属性"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#footprint-attributes"
---

# 贴片坐标、板面与旋转角度

在 PCB 编辑器打开**文件 → 制造输出 → 元件定位文件 (.pos, .gbr)**。选择 ASCII `.pos`、CSV 或 Gerber X3 及所需单位。

- **原点**可选择页面原点或钻孔/定位基准。定位坐标取自封装原点，偏心的库封装锚点会影响拾取坐标。

- **仅贴片**按封装属性筛选。排除含通孔焊盘的封装也可能移除混装贴片件。分别核对 DNP 与定位文件排除项。

![贴装原点、旋转角、底面](./assets/controls.svg)

- **正反面**可合并或分别输出。底面使用负 X 会改变坐标约定，按贴装厂要求选择变换方式。

- **旋转角**取自封装方向。在正反面各选一个不对称封装，将一脚位置与装配图对照，识别零度定义差异。
