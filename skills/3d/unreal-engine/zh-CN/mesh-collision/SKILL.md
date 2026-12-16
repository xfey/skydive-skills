---
name: unreal-engine-mesh-collision
title: "简单碰撞体与自动凸包分解"
description: "用低开销碰撞体贴合凹形静态网格体，同时保留重要开口。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["资产", "Auto Convex Collision", "Simple Collision", "Hull Count"]
sources:
  - title: "Epic Games · 为虚幻引擎静态网格体设置碰撞体积"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/setting-up-collisions-with-static-meshes-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 使用自动凸包碰撞工具将碰撞凸包添加至静态网格体"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/add-a-collision-hull-to-a-static-mesh-using-the-auto-convex-collision-tool-in-unreal-engine?application_version=5.6"
---

# 简单碰撞体与自动凸包分解

**静态网格体编辑器 → 碰撞 → 添加盒体简单碰撞**

用低开销碰撞体贴合凹形静态网格体，同时保留重要开口。

- 开启**显示 → 简单碰撞**。添加盒体、球体或胶囊体，选中线框，用 W/E/R 调整位置和大小。

- 新增形状会叠加。可在间隙周围摆放多个形状，需要完全重建时先用**移除碰撞**。

- **碰撞 → 自动凸包碰撞**把表面分解为若干凸块。单个凸包会跨过极点间的凹陷。

![基础体 / 单一形状 · 凸包 / 多块拟合 · 复杂碰撞 / 三角面](./assets/controls.svg)

- 增大**凸包数量**可增加分块，**凸包最大顶点数**控制单块轮廓，**凸包精确度**控制体素采样。点击应用。

- 切换复杂碰撞，对照三角面。使用**将复杂碰撞用作简单碰撞**后，该网格体自身无法作为动态刚体模拟。
