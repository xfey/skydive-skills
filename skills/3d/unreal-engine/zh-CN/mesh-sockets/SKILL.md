---
name: unreal-engine-mesh-sockets
title: "静态网格体、骨架与网格体专属插槽"
description: "选择附加变换的保存位置，并预览局部偏移。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["资产", "Socket Manager", "Skeleton Tree", "Mesh Socket"]
sources:
  - title: "Epic Games · 在虚幻引擎中为静态网格物体设置插槽并使用"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/using-sockets-with-static-meshes-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎中的骨骼网格体插槽"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/skeletal-mesh-sockets-in-unreal-engine?application_version=5.6"
---

# 静态网格体、骨架与网格体专属插槽

**静态网格体编辑器 → 窗口 → 插槽管理器 → 创建插槽**

选择附加变换的保存位置，并预览局部偏移。

- 命名静态网格体插槽，相对网格原点设置位置与旋转。指定**预览静态网格体**检查方向。

- 变形网格体可在**骨架树**中右键点击驱动骨骼 → **添加插槽**。偏移相对于该骨骼。

- 保存骨架可让兼容网格共用插槽。右键选**创建网格体插槽**可为单个骨骼网格体单独定位。

![网格 / 局部原点 · 骨骼 / 继承姿态 · 子项 / 相对偏移](./assets/controls.svg)

- 用**添加预览资产**后拖动动画时间轴。预览附加仅用于编辑器，运行时不会自动出现。

- 在蓝图中把组件挂到网格体下并选择**父项插槽**。将子组件相对位置和旋转归零、缩放设为1即可贴合插槽。
