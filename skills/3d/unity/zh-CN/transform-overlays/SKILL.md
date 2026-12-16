---
name: unity-transform-overlays
title: "工具覆盖层、轴心位置与控制柄坐标系"
description: "分别控制多选旋转中心和操纵轴方向。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["场景编辑", "Overlays", "Pivot", "Center", "Local", "Global"]
sources:
  - title: "Unity 6 · 定位游戏对象"
    url: "https://docs.unity3d.com/cn/current/Manual/PositioningGameObjects.html"
  - title: "Unity 6 · 显示或隐藏叠加层"
    url: "https://docs.unity3d.com/cn/current/Manual/display-and-hide-overlay.html"
---

# 工具覆盖层、轴心位置与控制柄坐标系

**Scene → Overlays → Tool Settings**

分别控制多选旋转中心和操纵轴方向。

- 在 Scene 中按 **反引号** 打开覆盖层菜单，分别开关各项。**Shift+反引号** 整体隐藏或恢复。

- 拖动抓柄将覆盖层停靠在边缘。**Tools** 用于选工具，**Tool Settings** 用于切换控制柄模式。

- 按 **W** 移动、**E** 旋转、**R** 缩放、**T** 使用矩形工具、**Y** 使用变换工具。拖轴杆限制单轴，拖方块沿双轴移动。

![Pivot 各自轴心 · Center 共同中心 · Local 轴随对象](./assets/controls.svg)

- **Pivot** 使用对象轴心，多选旋转时各自原地转动。**Center** 让选中对象绕共同中心旋转。

- **Local** 使控制柄跟随活动对象的旋转。**Global** 始终沿世界轴，即使对象本身有倾角。

- 两个下拉框都不会改写网格原点。子对象 Inspector 中的 Position 仍相对父级。
