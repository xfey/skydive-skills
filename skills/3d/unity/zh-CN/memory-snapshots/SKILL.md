---
name: unity-memory-snapshots
title: "内存分析器快照对比与引用追踪"
description: "对比同等播放器状态下的对象留存数量和大小，追踪引用归属。"
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["分析与构建", "Memory Profiler", "Snapshots", "Unity Objects", "References"]
sources:
  - title: "Memory Profiler 1.1 · Capture and import snapshots"
    url: "https://docs.unity3d.com/Packages/com.unity.memoryprofiler@1.1/manual/snapshot-capture.html"
  - title: "Memory Profiler 1.1 · Compare two snapshots"
    url: "https://docs.unity3d.com/Packages/com.unity.memoryprofiler@1.1/manual/snapshots-comparison.html"
  - title: "Memory Profiler 1.1 · References panel reference"
    url: "https://docs.unity3d.com/Packages/com.unity.memoryprofiler@1.1/manual/references-component.html"
---

# 内存分析器快照对比与引用追踪

**Window → Analysis → Memory Profiler**

对比同等播放器状态下的对象留存数量和大小，追踪引用归属。

- 通过包管理器安装 Memory Profiler。在 **Attach to Player** 选择已连接的开发播放器或编辑器。

- 稳定后按 **Capture** 采集基线。保持采集选项和目标一致。编辑器快照包含编辑器对象与缓存。

- 重复加载与卸载，回到基线状态再次采集。捕获会暂停执行并占用临时内存。

![A 基线快照 · B − A 大小与数量差 · References 持有者](./assets/controls.svg)

- 打开 **Snapshots → Compare Snapshots**。基线放 A，后次放 B。按类型查看 Unity Objects，根据大小差或数量差排序。

- 单独打开后次快照。选择增长的对象，在 **References → Referenced By** 追踪持有者，区分向外引用。

- 再对比一轮。一次性缓存增长可能趋稳，同一持有者下存活实例持续增加更值得排查。
