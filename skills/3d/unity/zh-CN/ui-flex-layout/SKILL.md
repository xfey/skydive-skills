---
name: unity-ui-flex-layout
title: "UI Toolkit 弹性布局轴向、增长与绝对边距"
description: "沿行列分配剩余空间，让覆盖元素脱离常规布局。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["界面与物理", "UI Builder", "Flex Grow", "Align Items", "Justify Content"]
sources:
  - title: "Unity 6 · 使用布局引擎定位元素"
    url: "https://docs.unity3d.com/cn/current/Manual/UIE-LayoutEngine.html"
  - title: "Unity 6 · 使用元素"
    url: "https://docs.unity3d.com/cn/current/Manual/UIB-structuring-ui-elements.html"
---

# UI Toolkit 弹性布局轴向、增长与绝对边距

**UI Builder → Hierarchy → container → Inspector → Flex**

沿行列分配剩余空间，让覆盖元素脱离常规布局。

- **Direction** 选 Column 让主轴纵向排列，Row 让主轴水平排列。交叉轴与主轴垂直。

- **Align** 中的 **Justify Content** 分配主轴空间，**Align Items** 控制交叉轴。子项用 **Align Self** 单独覆盖。

- 子项 **Basis** 设主轴初始尺寸，**Grow** 分配正余量。增长值相同则增加量相等，初始尺寸仍可不同。

![Column 纵向主轴 · Row 分配宽度 · Absolute 边缘约束](./assets/controls.svg)

- 等宽列可将基准设零并使用同一正增长值。空间不足时 **Shrink** 允许压缩，受最小尺寸限制。

- 覆盖元素选 **Position → Absolute** 脱离同级布局。指定 Left 与 Right，宽度设自动即可跟随父宽。

- 未设置的边没有约束，零边距表示贴边。拖动 Builder 预览区尺寸检查多余约束。
