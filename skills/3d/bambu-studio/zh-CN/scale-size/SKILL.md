---
name: bambu-studio-scale-size
title: "等比例缩放、单轴比例与精确尺寸"
description: "用毫米指定包围尺寸，或按百分比分别缩放各轴。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["缩放", "大小", "等比例缩放"]
sources:
  - title: "Bambu Lab Wiki · Bambu Studio 工具栏"
    url: "https://wiki.bambulab.com/zh/bambu-studio/skills"
  - title: "BambuStudio · GizmoObjectManipulation.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Gizmos/GizmoObjectManipulation.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 等比例缩放、单轴比例与精确尺寸

**准备 → 缩放**（**S**，Windows/Linux 相同）。选父对象调整整组，选子零件只改变该零件。

- **大小**读毫米，**缩放**读百分比。锁定**等比例缩放**后改一边，另外两边按相同比例变化。

- 原宽 40 mm、目标 60 mm，可在 X 大小填 60，或输入原尺寸的 150%。模型已经缩放过时直接填目标大小，避免重复计算比例。

![150% · 等比例 / 150% · 仅 X](./assets/controls.svg)

- 解锁后可分别改 X、Y、Z。只拉伸 X 会把 XY 平面内的圆孔变成椭圆。

- 轴向包围尺寸会随旋转改变。按外形尺寸配合前，先确认坐标系。
