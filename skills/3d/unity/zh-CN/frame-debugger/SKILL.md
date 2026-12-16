---
name: unity-frame-debugger
title: "帧调试器逐步绘制与 SRP 批次中断"
description: "查找改变渲染目标的绘制事件，读取相邻 SRP 批次断开的原因。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["分析与构建", "Frame Debugger", "SRP Batcher", "Draw Calls", "Shader Keywords"]
sources:
  - title: "Unity 6 · 调试帧"
    url: "https://docs.unity3d.com/cn/current/Manual/FrameDebugger-debug.html"
  - title: "Unity 6 · 对 URP 中的 SRP 批处理程序进行故障排除"
    url: "https://docs.unity3d.com/cn/current/Manual/SRPBatcher-Profile.html"
---

# 帧调试器逐步绘制与 SRP 批次中断

**Window → Analysis → Frame Debugger → Enable**

查找改变渲染目标的绘制事件，读取相邻 SRP 批次断开的原因。

- 选择编辑器或兼容的已连接播放器。事件层级列出一帧中的渲染命令。

- 展开摄像机和通道组，拖事件滑块或逐事件步进。目标显示截至当前事件的绘制结果。

- 比较画面变化前后的事件。在详情查看可用的渲染目标、网格、着色器通道、关键字与绑定纹理。

![Step 逐事件 · SRP Batch 多次绘制 · Break 变体切换](./assets/controls.svg)

- URP 开启 **SRP Batcher** 后展开不透明通道及其中的 **RenderLoopNewBatcher.Draw**，选中 **SRP Batch**。

- 查看绘制次数及与上一批断开的原因。比较着色器和关键字集合，不同变体可能拆批。

- SRP 批处理减少 CPU 状态准备开销，仍可包含多次绘制。点 **Disable** 恢复渲染，再用 Profiler 单独测量 CPU 成本。
