---
name: kicad-vrml-export
title: "VRML 比例与模型相对路径"
description: "导出电路板外观并收集引用的 WRL 文件，方便整体迁移。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["PCB 编辑器", "VRML", ".wrl", "相对路径", "3D 导出"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · VRML 导出"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#vrml-exporter"
  - title: "KiCad 9.0 · PCB 编辑器 · 3D 模型"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#footprint-3d-models"
---

# VRML 比例与模型相对路径

在 PCB 编辑器选择**文件 → 导出 → VRML**。`.wrl` 场景包括电路板和可用的 VRML 封装模型。

- **单位**控制场景比例。选择目标查看器使用的单位，导入后核对一项已知板尺寸。

- **原点**控制场景基准。需要与另一模型对齐时可指定自定义坐标。

![场景基准、VRML 组件、相对路径资源](./assets/controls.svg)

- 启用**复制 3D 模型文件**将外部模型收集到子目录。选择相对路径，让电路板文件在迁移后仍可解析引用。

- 用 **DNP 和未指定类型筛选**控制器件范围。将电路板 WRL 与模型目录一起迁移，保持相对路径不变。
