---
name: unreal-engine-camera-cuts
title: "摄像机镜头切换、混合与视口锁定"
description: "按时间指定活动摄像机，预览渲染时使用的剪辑。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["影视", "Camera Cuts", "Can Blend", "Lock Viewport"]
sources:
  - title: "Epic Games · 虚幻引擎中的过场动画摄像机镜头切换轨道"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/cinematic-camera-cut-track-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎中的过场动画摄像机"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/cinematic-cameras-in-unreal-engine?application_version=5.5"
---

# 摄像机镜头切换、混合与视口锁定

**Sequencer → +轨道 → 摄像机镜头切换轨道**

按时间指定活动摄像机，预览渲染时使用的剪辑。

- 工具栏摄像机按钮可创建并绑定过场动画摄像机。已有摄像机从大纲视图拖入Sequencer。

- 定位播放头，在镜头切换轨道点**+摄像机**并选择绑定。在下个切点重复并选另一摄像机。

- 拖动共有边界改变切点。让分段覆盖完整播放范围，避免出现意外的默认视角。

![绑定 / 摄像机 · 边界 / 硬切 · 重叠 / 混合](./assets/controls.svg)

- 在轨道上点击**将视口锁定到摄像机镜头切换**预览当前摄像机。独立导航前先解锁。

- 右键轨道 → **可混合（Can Blend）**。重叠分段边缘可混合摄像机变换与属性。重叠越短，过渡越快。
