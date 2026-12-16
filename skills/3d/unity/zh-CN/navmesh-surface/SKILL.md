---
name: unity-navmesh-surface
title: "导航网格表面收集范围与代理净空"
description: "按代理类型烘焙通行净空，限定各表面收集的几何体。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["界面与物理", "AI Navigation", "NavMeshSurface", "Agent Type", "Voxel Size"]
sources:
  - title: "AI Navigation 2.0 · NavMesh Surface component"
    url: "https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/NavMeshSurface.html"
  - title: "AI Navigation 2.0 · Navigation window"
    url: "https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/NavigationWindow.html"
---

# 导航网格表面收集范围与代理净空

**Window → AI → Navigation → Agents**

按代理类型烘焙通行净空，限定各表面收集的几何体。

- 安装 AI Navigation 2.x 后创建代理类型。Radius 决定可行走边缘内缩，Height 决定垂直净空。

- **Step Height** 控制可跨越高度，**Max Slope** 限制可走坡角。不同净空需按类型分别烘焙。

- 在检视面板添加 **Navigation → NavMesh Surface**，选择 **Agent Type**。NavMesh Agent 也需匹配此类型。

![Collect 层筛选 · Radius 边缘净空 · Bake 可行走区域](./assets/controls.svg)

- **Collect Objects** 可收集全部、指定体积或当前对象层级。用 **Include Layers** 进一步限定几何体。

- **Use Geometry** 选择渲染网格或物理碰撞体。粗略碰撞体可能封住可见缺口。减小 **Override Voxel Size** 可细分狭道，也会增加烘焙成本。

- 在组件点 **Bake**，从导航覆盖层查看蓝色区域。只改运行时代理半径无法重新打开烘焙时封闭的窄道。
