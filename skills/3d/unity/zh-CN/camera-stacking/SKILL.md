---
name: unity-camera-stacking
title: "基础与叠加摄像机堆叠及深度"
description: "排列摄像机输出、划分可见层，决定叠加摄像机是否继承深度。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["渲染特效", "URP", "Camera Stack", "Culling Mask", "Clear Depth"]
sources:
  - title: "Unity 6 · 在 URP 中管理摄像机堆栈的添加与移除操作"
    url: "https://docs.unity3d.com/cn/current/Manual/urp/cameras/add-and-remove-cameras-in-a-stack.html"
  - title: "Unity 6 · URP 的 Camera Inspector 窗口参考"
    url: "https://docs.unity3d.com/cn/current/Manual/urp/camera-component-reference.html"
---

# 基础与叠加摄像机堆叠及深度

**Camera Inspector → Render Type → Base**

排列摄像机输出、划分可见层，决定叠加摄像机是否继承深度。

- 使用支持堆叠的通用渲染器。基础摄像机决定输出目标并显示 **Stack**。

- 另一个摄像机选择 **Overlay** 和兼容渲染器。叠加摄像机须加入基础摄像机堆栈才会输出。

- 回到 **Base → Stack → +** 添加叠加摄像机，拖动排序。靠后的条目在之前颜色之上绘制。

![Base 基础颜色 · Overlay 沿用深度 · Stack 合成输出](./assets/controls.svg)

- 各摄像机用 **Rendering → Culling Mask** 划分游戏对象层。同一层重复包含可能导致重复绘制。

- 关闭 **Clear Depth** 可沿用先前深度测试。匹配投影与视点以获得一致遮挡。

- 开启 **Clear Depth** 保留先前颜色并重置遮挡。只做一次最终后期处理时，仅在最后一台活动摄像机开启。
