---
name: unity-cpu-profiler
title: "CPU 时间轴、层级视图与分配调用栈"
description: "按时间查看并行采样，再定位总耗时、自身耗时与内存分配。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["分析与构建", "CPU Usage", "Timeline", "Hierarchy", "Self ms", "GC.Alloc"]
sources:
  - title: "Unity 6 · CPU 使用分析器模块参考"
    url: "https://docs.unity3d.com/cn/current/Manual/ProfilerCPU.html"
  - title: "Unity 6 · 在 CPU 使用情况性能分析器模块中导航"
    url: "https://docs.unity3d.com/cn/current/Manual/profiler-cpu-navigating.html"
---

# CPU 时间轴、层级视图与分配调用栈

**Window → Analysis → Profiler → CPU Usage**

按时间查看并行采样，再定位总耗时、自身耗时与内存分配。

- 选择已录制帧。60 帧每秒的预算约为 16.67 毫秒，120 帧每秒约为 8.33 毫秒。

- 下方选 **Timeline**，展开主线程、渲染线程与工作线程。横向宽度表示耗时，嵌套表示子调用。

- 选中标记按 **F** 聚焦。分析等待前对照同一时段的线程。并行时长有重叠，不能直接相加。

![Timeline 线程重叠 · Hierarchy 含子调用 · Self ms 扣除子调用](./assets/controls.svg)

- 切到 **Hierarchy** 选线程。按 **Time ms** 查看含子调用耗时，按 **Self ms** 查看扣除子调用后的耗时。

- 查看 **Calls** 区分高频小采样与单次高耗时调用。**GC Alloc** 表示帧内托管内存分配字节数。

- 重新录制前启用 **Call Stacks → GC.Alloc**。选择分配采样查看调用栈，无需记录每个托管调用。
