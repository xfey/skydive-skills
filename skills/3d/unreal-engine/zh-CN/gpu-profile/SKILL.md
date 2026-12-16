---
name: unreal-engine-gpu-profile
title: "GPU可视化工具与UE 5.6 GPU分析"
description: "捕获单帧GPU工作，解读分层通道与异步耗时。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["交付", "GPU Visualizer", "ProfileGPU", "GPU Profiler 2.0"]
sources:
  - title: "Epic Games · 虚幻引擎5.6版本说明"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/unreal-engine-5-6-release-notes?application_version=5.6"
  - title: "Epic Games · 虚幻引擎Stat命令"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/stat-commands-in-unreal-engine?application_version=5.5"
---

# GPU可视化工具与UE 5.6 GPU分析

**聚焦视口 → ⇧⌘,（Ctrl+Shift+,）或控制台 → ProfileGPU**

捕获单帧GPU工作，解读分层通道与异步耗时。

- 先用 `stat gpu` 找到代表性帧。在支持GPU时间戳且已启用的渲染后端使用 `ProfileGPU`。

- 在提供 **GPU可视化工具** 的版本中展开捕获帧树。选中条形定位BasePass、ShadowDepths或PostProcessing等通道。

- 父项包含嵌套通道的耗时。比较同级成本后展开最大项，避免重复计算子项。

![捕获 / 单帧 · 展开 / 通道树 · 队列 / 重叠](./assets/controls.svg)

- UE 5.6引入 **GPU Profiler 2.0**。旧弹窗未出现时在**输出日志**查看ProfileGPU报告。GPU时间轴可在Timing Insights查看。

- 按同一时间戳对照图形和异步计算轨道。同时运行的通道会重叠。等待栅栏时一个队列可能空闲，另一个仍在工作。
