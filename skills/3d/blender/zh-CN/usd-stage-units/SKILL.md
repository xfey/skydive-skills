---
name: blender-usd-stage-units
title: "USD 舞台单位、向上轴与资产引用"
description: "按 metersPerUnit 与 upAxis 换算场景变换，保留根层级与纹理引用。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["USD", "每单位米数", "向上轴", "根基图元", "USDZ"]
sources:
  - title: "Blender 4.5 · 通用场景描述（USD）"
    url: "https://docs.blender.org/manual/zh-hans/4.5/files/import_export/usd.html"
  - title: "Blender 5.0 · 通用场景描述（USD）"
    url: "https://docs.blender.org/manual/zh-hans/5.0/files/import_export/usd.html"
---

# USD 舞台单位、向上轴与资产引用

舞台单位描述一个坐标单位的实际长度，0.01 表示厘米。

- 打开 **文件 → 导出 → 通用场景描述**。**.usda** 为文本，**.usdc** 为二进制层，**.usdz** 为包。将 **根基图元** 设为 `/Root` 等路径可统一容纳导出物体。

- 在 **单位** 中选接收舞台的单位。自定义时设 **每单位米数**。坐标距离 250、每单位 0.01 米对应 **2.5 米**。

- Z 向上的舞台保留原轴向。目标为 Y 向上时，打开 **转换坐标系** 并选择 Y 向上。Blender 导入 Y 向上舞台时会自动旋转。

![USD 坐标与实际长度](./assets/controls.svg)

- 启用 **相对路径** 时按记录的相对位置一起迁移引用文件。**导出纹理 → 新建路径** 将图像复制到同级 textures 文件夹。

- 用 **文件 → 导入 → 通用场景描述**。**应用单位转换比例** 在 **缩放** 之外再按舞台元数据换算。先设缩放 1，避免重复换算。
