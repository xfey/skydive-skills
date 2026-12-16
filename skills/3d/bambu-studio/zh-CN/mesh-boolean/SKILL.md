---
name: bambu-studio-mesh-boolean
title: "布尔运算的运算体与结果"
description: "安排差集的先后顺序，区分并集与交集。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["布尔运算", "并集", "组合", "差集", "交集", "保留原模型"]
sources:
  - title: "Bambu Lab Wiki · 布尔运算"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/mesh-boolean"
  - title: "BambuStudio · GLGizmoMeshBoolean.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Gizmos/GLGizmoMeshBoolean.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 布尔运算的运算体与结果

**准备 → 布尔运算**（三平台 **B**）。选至少两个对象，或选含多个网格的父对象进行零件运算。

- **并集**合并占用体积并消去内部重叠。若之后还要分别定位各组件，可用**组合**保留零件。

- 做**差集**时把主体放 A，切除体放 B。交换两组会改变保留侧。贯穿切除时让切除体伸出两面。

![差集 · A − B / 交集 · A ∩ B](./assets/controls.svg)

- **交集**仅保留公共体积。只共边或贴面的两个实体没有公共体积。

- 有**保留原模型**选项时可保留运算体作对照。失败时先修复开边、自交，再确保实体确实相交。
