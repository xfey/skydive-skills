---
name: unreal-engine-frame-stats
title: "帧预算、线程耗时与渲染计数"
description: "先识别限制帧率的线程或GPU，再深入各渲染通道。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["交付", "stat unit", "stat fps", "stat gpu", "stat rhi", "stat scenerendering"]
sources:
  - title: "Epic Games · 虚幻引擎Stat命令"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/stat-commands-in-unreal-engine?application_version=5.5"
  - title: "Epic Games · 虚幻引擎性能分析与配置的简介"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/introduction-to-performance-profiling-and-configuration-in-unreal-engine?application_version=5.6"
---

# 帧预算、线程耗时与渲染计数

**运行视口 → 控制台（~）或窗口 → 输出日志 → Cmd**

先识别限制帧率的线程或GPU，再深入各渲染通道。

- 输入 `stat fps` 查看帧率，用 `stat unit` 查看毫秒耗时。预算 = 1000 ÷ 目标帧率。60帧每秒对应约16.67毫秒。

- 对照Frame、Game、Draw、RHIT与GPU。各阶段并行重叠。Game高偏向游戏逻辑，Draw高偏向渲染线程，GPU高偏向设备计算。

- 用 `stat gpu` 查看支持的通道耗时。保持分辨率、摄像机与可伸缩性一致。帧率上限与垂直同步可能引入等待。

![Unit / 毫秒 · GPU / 通道 · RHI / 图元](./assets/controls.svg)

- 用 `stat rhi` 查看绘制调用、图元与资源计数。`stat scenerendering` 细分场景渲染工作与网格体绘制统计。

- 再次输入同一命令可关闭该组，或用 `stat none` 清除叠层。PIE运行时向视口发送命令要保持焦点。
