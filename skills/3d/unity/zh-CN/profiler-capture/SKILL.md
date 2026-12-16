---
name: unity-profiler-capture
title: "性能分析器目标、编辑器开销与深度分析"
description: "采集有代表性的播放器帧，分辨编辑器与分析工具自身的开销。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["分析与构建", "Profiler", "Play Mode", "EditorLoop", "Deep Profile", "Development Build"]
sources:
  - title: "Unity 6 · 将性能分析器连接到数据源上"
    url: "https://docs.unity3d.com/cn/current/Manual/profiler-profiling-applications.html"
  - title: "Unity 6 · 播放模式和编辑器配置文件样本"
    url: "https://docs.unity3d.com/cn/current/Manual/profiler-play-edit-samples.html"
  - title: "Unity 6 · 检测所有函数调用"
    url: "https://docs.unity3d.com/cn/current/Manual/profiler-deep-profiling.html"
---

# 性能分析器目标、编辑器开销与深度分析

**Window → Analysis → Profiler** · **⌘7** (Ctrl+7)

采集有代表性的播放器帧，分辨编辑器与分析工具自身的开销。

- 选择 **Play Mode** 查看运行中的游戏，或选 **Editor** 包含检视面板重绘、资源导入等编辑器活动。

- 开启 **Record**，复现目标区间后停止录制以保留帧。选一个尖峰和相邻正常帧比较。

- 在 CPU Usage 比较 **PlayerLoop** 与 **EditorLoop**。播放模式共用编辑器进程，编辑器工作仍会影响帧时长。

![Editor 共用进程 · Player 目标设备 · Deep Profile 托管调用](./assets/controls.svg)

- 设备采集在 **File → Build Profiles** 开启 **Development Build** 和 **Autoconnect Profiler**，再点 **Build And Run**。在目标列表确认播放器名称。

- **Deep Profile** 记录托管调用细节，会增加 CPU 和内存负担。分析播放器时按需在构建中启用 **Deep Profiling Support**。

- 仅对可疑短区间深度采集。比较耗时时在同一目标关闭后重测。用工具栏保存记录。
