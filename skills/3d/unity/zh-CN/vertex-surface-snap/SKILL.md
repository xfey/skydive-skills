---
name: unity-vertex-surface-snap
title: "顶点对齐与碰撞体表面对齐"
description: "使用网格顶点作为临时拖动点，或将控制柄投到碰撞体表面。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["场景编辑", "Move", "Vertex Snapping", "Surface Snapping"]
sources:
  - title: "Unity 6 · 定位游戏对象"
    url: "https://docs.unity3d.com/cn/current/Manual/PositioningGameObjects.html"
  - title: "Unity 6 · 场景拾取控件"
    url: "https://docs.unity3d.com/cn/current/Manual/ScenePickingControls.html"
---

# 顶点对齐与碰撞体表面对齐

**Scene → Tools → Move (W)**

使用网格顶点作为临时拖动点，或将控制柄投到碰撞体表面。

- 选中源网格，调整视角让起点和目标角点都可见。

- 先按住 **V**，再移动鼠标。控制柄会在源网格的实际顶点之间跳转。

- 从选定顶点按左键拖向目标顶点。先松鼠标再松 **V**。**Shift+V** 可切换持续顶点对齐。

![V 源顶点 · V + drag 角点重合 · Shift + ⌘ (Ctrl) 碰撞体交点](./assets/controls.svg)

- 要贴合表面，按住 **Shift+⌘**（Shift+Ctrl）拖移动控制柄，指向带 3D 碰撞体的目标。

- 在 **V** 拖动过程中加按这组键，可让所抓顶点落到表面。粗略的盒型碰撞体可能高于可见网格。

- 对齐只移动对象，保留原轴心。贴到斜面后可按 **E** 单独检查朝向。
