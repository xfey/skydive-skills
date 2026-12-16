---
name: unity-gpu-rendering
title: "GPU 用时与渲染模块计数器"
description: "结合图形 API 支持情况，对照 GPU 耗时、几何量与状态切换。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["分析与构建", "GPU Usage", "Rendering", "SetPass Calls", "Batches"]
sources:
  - title: "Unity 6 · GPU 使用分析器模块"
    url: "https://docs.unity3d.com/cn/current/Manual/ProfilerGPU.html"
  - title: "Unity 6 · 渲染性能分析器模块"
    url: "https://docs.unity3d.com/cn/current/Manual/ProfilerRendering.html"
---

# GPU 用时与渲染模块计数器

**Window → Analysis → Profiler → Profiler Modules**

结合图形 API 支持情况，对照 GPU 耗时、几何量与状态切换。

- 启用 **GPU Usage** 和 **Rendering** 后重新录制。开启 GPU 计时会增加开销。

- Unity 6.0 的 GPU 模块不支持 macOS Metal 计时。受支持的 Windows Direct3D 11 播放器需关闭 **Player Settings → Graphics Jobs** 才能采集计时。

- 在 GPU Usage 选帧并展开耗时通道。GPU 执行可能滞后 CPU 提交数帧。

![GPU 通道耗时 · Batches 绘制批次 · SetPass 状态切换](./assets/controls.svg)

- 比较 **Rendering** 的 Batches、SetPass Calls、Triangles 与 Vertices。SetPass 统计着色器通道切换，批次表示提交的绘制工作。

- 固定摄像机并降低渲染分辨率。几何量相近但 GPU 用时显著下降，提示像素着色或带宽压力。

- 结合图形计时查看 CPU 渲染线程等待。即使 GPU 尚有余量，帧节奏与垂直同步也可能引入等待。
