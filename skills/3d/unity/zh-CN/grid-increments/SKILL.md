---
name: unity-grid-increments
title: "绝对网格对齐与增量变换"
description: "按步长保留初始偏移，或沿指定世界轴消除偏移。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["场景编辑", "Grid and Snap", "Global", "Align Selected"]
sources:
  - title: "Unity 6 · 网格和对齐工具栏覆层"
    url: "https://docs.unity3d.com/cn/current/Manual/GridAndSnapOverlay.html"
  - title: "Unity 6 · 以增量方式移动、旋转和缩放"
    url: "https://docs.unity3d.com/cn/current/Manual/SnapIncrements.html"
---

# 绝对网格对齐与增量变换

**Scene → Grid and Snap → Snapping**

按步长保留初始偏移，或沿指定世界轴消除偏移。

- 打开磁铁旁的下拉菜单。**Grid Size** 同时控制移动步长和网格间距，取消轴联动可分别设置。

- 自动对齐需按 **W** 并在 Tool Settings 选 **Global**。按反斜杠键切换 **Snap to Grid**。

- 单次纠偏用 **Align Selected** 指定 X、Y 或 Z。**⌘+反斜杠**（Ctrl+反斜杠）将选中项沿全部轴推到网格。

![X = 0.2 初始偏移 · X = 1.2 相对移动 +1 · X = 1.0 就近对齐](./assets/controls.svg)

- 关闭自动对齐，按住 **⌘**（Ctrl）拖动辅助图标即可按增量移动。从 X = 0.2 前进一步 1 得到 1.2。

- **Rotate** 按角度、**Scale** 按缩放增量独立设置。步长 15° 时，转四分之一圈需六步。

- **Grid Visual → Grid Plane** 更换显示平面。隐藏网格不会关闭对齐。
