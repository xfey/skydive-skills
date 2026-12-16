---
name: bambu-studio-move-rotate
title: "世界坐标与物体坐标下的移动旋转"
description: "相对父对象定位零件，区分平移与旋转。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["移动", "位置", "世界坐标", "物体坐标", "对象", "旋转"]
sources:
  - title: "Bambu Lab Wiki · Bambu Studio 移动功能"
    url: "https://wiki.bambulab.com/zh/bambu-studio/skills/move"
  - title: "BambuStudio · GizmoObjectManipulation.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Gizmos/GizmoObjectManipulation.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 世界坐标与物体坐标下的移动旋转

**准备 → 移动**（三平台均为 **M**）。拖轴箭头限制方向，或输入毫米单位的**位置**后按回车。

- **世界坐标**沿盘面坐标轴，**物体坐标**随对象转动，局部 X 可能斜穿盘面。

- 完整对象会回落至打印板。要单独抬高组件，先展开**对象**，选中子零件再改 Z。

![世界坐标轴 / 旋转后的局部轴](./assets/controls.svg)

- 按 **R** 打开**旋转**，拖彩色圆环。相对角度在当前姿态上累加，绝对角度指定目标值。

- 绕 Z 改变平面方向。绕 X 或 Y 倾斜可能改变最低点，因此先倾斜再确定最终 XY 位置。
