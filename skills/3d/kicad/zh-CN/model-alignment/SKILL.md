---
name: kicad-model-alignment
title: "STEP 与 WRL 模型对齐"
description: "以封装锚点、板面和一脚方向为基准对齐三维模型。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["封装编辑器", "3D 模型", "STEP", "WRL", "偏移"]
sources:
  - title: "KiCad 9.0 · PCB 编辑器 · 3D 模型"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#footprint-3d-models"
  - title: "KiCad 9.0 · PCB 编辑器 · 在封装中嵌入文件"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#fp-embedding-files"
  - title: "KiCad 9.0 · PCB 编辑器 · 3D 查看器"
    url: "https://docs.kicad.org/9.0/zh/pcbnew/pcbnew.html#threed-viewer"
---

# STEP 与 WRL 模型对齐

在封装编辑器打开**封装属性 → 3D 模型**。添加 STEP 或 VRML（`.wrl`）文件并启用预览。

- **路径**可用 `${KICAD9_3DMODEL_DIR}` 引用已安装的模型，或用 `${KIPRJMOD}` 引用工程文件。KiCad 8 使用 `${KICAD8_3DMODEL_DIR}`。

- **比例**默认为 1。调整位置前先比较引脚和焊盘节距。单位不符会影响所有跨度。

![核对节距、对准一脚、Z 偏移](./assets/controls.svg)

- 绕 X 或 Y 轴**旋转**可修正竖立或倒置的本体。绕 Z 轴旋转可在俯视图中对准一脚。

- 沿 X、Y **偏移**使引脚落在焊盘上。用侧视图调整 Z 向安装高度。这些变换不会移动铜箔和封装锚点。
