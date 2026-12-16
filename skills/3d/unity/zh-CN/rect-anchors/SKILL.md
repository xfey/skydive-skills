---
name: unity-rect-anchors
title: "矩形变换锚点、拉伸与轴心预设"
description: "读懂归一化锚点跨度、像素偏移与预设组合键。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["界面与物理", "uGUI", "Rect Transform", "Anchor Presets", "Pivot"]
sources:
  - title: "uGUI 2.0 · Basic Layout"
    url: "https://docs.unity3d.com/Packages/com.unity.ugui@2.0/manual/UIBasicLayout.html"
  - title: "uGUI 2.0 · Rect Transform"
    url: "https://docs.unity3d.com/Packages/com.unity.ugui@2.0/manual/class-RectTransform.html"
---

# 矩形变换锚点、拉伸与轴心预设

**Inspector → Rect Transform → Anchor Presets**

读懂归一化锚点跨度、像素偏移与预设组合键。

- 选画布子对象按 **T** 启用矩形工具，打开检视面板中的锚点示意图。

- **Anchor Min/Max** 使用父矩形坐标，左下 (0,0)，右上 (1,1)。横向锚点重合时显示 Pos X 与 Width。

- 横向分离后出现 **Left/Right** 边距。宽度等于父宽乘锚点跨度减去左右边距。纵向分离则显示 Top/Bottom。

![Fixed 位置与宽度 · Stretch 左右边距 · Pivot 尺寸变化原点](./assets/controls.svg)

- 父宽 600、水平全拉伸、两边各 24 时，子宽为 552。父宽增加多少，子宽也随之增加多少。

- 单击预设改锚点，加 **Shift** 同改轴心，加 **Option**（Alt）同改位置，同时按下两键对齐三项。

- **Pivot** 是子矩形内部的归一化轴心。旋转、缩放和内容驱动尺寸都以它为基准。Y 为 1 时增加高度会保持顶部固定。
