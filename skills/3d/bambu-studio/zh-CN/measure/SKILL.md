---
name: bambu-studio-measure
title: "测量边长、直径与偏移"
description: "读取几何特征，区分直线距离与 XYZ 分量。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["测量", "Shift + 左键", "Esc", "XYZ距离"]
sources:
  - title: "Bambu Lab Wiki · 测量工具"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/measurement_tool"
  - title: "BambuStudio · GLGizmoMeasure.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Gizmos/GLGizmoMeasure.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 测量边长、直径与偏移

**准备 → 测量**（三平台 **U**）作用于选中几何。要跨对象量间隙，先同时选中两个对象再开工具。

- 悬停识别顶点、边或平面，点击高亮特征。**Shift + 左键**可在表面取点，**Esc** 取消一次选择。

- 选圆周可读半径和直径。若只显示短线，说明拾取了单个三角面的边。

![圆直径 / XYZ 分量](./assets/controls.svg)

- 再选第二个特征。用 **XYZ距离**读单轴偏移，用直线距离读对角线。同高时 XY 分量为 3 和 4 mm，直线距离为 5 mm。

- 测夹角选两条直线或两个平面。若法线落在倒角上，改选远离圆角的平面。
